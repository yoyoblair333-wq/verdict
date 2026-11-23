#!/usr/bin/env python3
"""
settlement_live_run.py - deploy SettlementCourt + ReputationLedger to GenLayer studionet
and run the whole "did they hold up their end?" story, appeal and reputation bridge included.

    python scripts/settlement_live_run.py [--out docs/live/settlement-run.json]

Throwaway keys (funded for free with sim_fundAccount) live in .settlement/keys.json,
which is gitignored. Every value written to the output file is what the chain returned.
Re-running resumes: steps that already have a tx hash are not sent again.

Roles
  owner    deploys both contracts and acts as the relayer (the bridge)
  claimant opens the cases
  pro      a freelancer who OPTS IN to the ReputationLedger
  quiet    a freelancer who never opts in (the ledger must decline to score them)
"""

import argparse
import hashlib
import json
import os
import time

from eth_account import Account
from genlayer_py import create_account, create_client
from genlayer_py.chains import studionet

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = os.path.join(ROOT, ".settlement", "keys.json")
WEI = 10**18
EXPLORER = "https://explorer-studio.genlayer.com"

# Case 1: a website job where the work is mixed (expected PARTIAL-type ruling).
TERMS_1 = ("Client hired [NAME] to rebuild a small bakery website for a flat fee of [AMOUNT], due by [NUMBER] "
           "weeks. Agreed scope: a new home page, an online order form that emails the shop, and a mobile layout. "
           "Freelancer account: the home page went live on time and the client approved it in writing. The order "
           "form was delivered but never sends the email; the client reported it twice and got no fix. The mobile "
           "layout was delivered and the client says it works on her phone.")
DELIV_1 = ["New home page, live and approved", "Online order form that emails the shop", "Mobile layout"]

# Case 2: a logo job, fully delivered (expected FULFILLED) - subject never opted in.
TERMS_2 = ("Client paid [AMOUNT] for a logo package from [NAME]. Agreed scope: three logo concepts, one round of "
           "revisions on the chosen concept, and final files in vector and transparent image formats. Both sides "
           "agree all three concepts arrived, the revision was done the same week, and the final files were "
           "delivered and opened without problems. The client has no complaint and is asking for a record only.")
DELIV_2 = ["Three logo concepts", "One round of revisions", "Final vector and transparent image files"]

# Case 4: a translation job that was not delivered (expected NOT_FULFILLED), taken all
# the way up the ladder 3 -> 5 -> 7 jurors, after which the court closes it on its own.
TERMS_4 = ("Client paid [NAME] a deposit of [AMOUNT] to translate a restaurant menu into Spanish and to "
           "proofread the printed version before it went to the printer. Freelancer account: the translation "
           "was never sent; after the deadline passed the freelancer said they were too busy and stopped "
           "replying. The client had the menu translated by someone else and never received a proofread "
           "either. The freelancer does not dispute that nothing was delivered.")
DELIV_4 = ["Spanish translation of the menu", "Proofread of the printed menu"]

# Case 3: not redacted (raw phone number + email) - must be refused before any model call.
TERMS_3 = ("Client hired Dana at dana.k@example.com, phone 555 201 7788, to paint a fence for 400 dollars. "
           "The fence was half painted and Dana stopped answering.")
DELIV_3 = ["Paint the whole fence"]


def say(*a):
    print(*a, flush=True)


def hexs(tx):
    h = tx.hex() if hasattr(tx, "hex") else str(tx)
    return h if h.startswith("0x") else "0x" + h


def jsonable(x):
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, (bytes, bytearray)):
        return "0x" + bytes(x).hex()
    if isinstance(x, (str, int, float, bool)) or x is None:
        return x
    return str(x)


def keys():
    os.makedirs(os.path.dirname(KEYS), exist_ok=True)
    k = json.load(open(KEYS)) if os.path.exists(KEYS) else {}
    for role in ("owner", "claimant", "pro", "quiet"):
        if role not in k:
            k[role] = "0x" + bytes(create_account().key).hex()
    with open(KEYS, "w") as fh:
        json.dump(k, fh)
    return {r: Account.from_key(v) for r, v in k.items()}


def submit(send, attempts=5):
    for i in range(attempts):
        try:
            return send()
        except Exception as e:
            if i == attempts - 1:
                raise
            say(f"  submit failed ({str(e)[:140]}); retrying in 10s")
            time.sleep(10)


def summarize(t):
    cd = t.get("consensus_data") or {}
    votes = sorted((cd.get("votes") or {}).values())
    lr = cd.get("leader_receipt")
    lr = lr[0] if isinstance(lr, list) and lr else (lr or {})
    blob = json.dumps(jsonable(t))
    err = None
    for tag in ("[EXPECTED]", "[REJECTED]", "[LLM_ERROR]"):
        i = blob.find(tag)
        if i >= 0:
            err = blob[i:i + 180].split('"')[0].split("\\")[0]
            break
    lc = t.get("lifecycle") or {}
    return {"status": f"{lc.get('state')}/{lc.get('outcome')}", "result": t.get("result_name"),
            "execution": lr.get("execution_result"), "votes": votes, "error": err,
            "fee_paid_wei": str(((t.get("data") or {}).get("fee_value")) or "")}


def wait(client, tx):
    client.wait_for_transaction_receipt(transaction_hash=tx, interval=5000, retries=360)
    return client.get_transaction(tx)


def fees_for(client, kind="base"):
    """Studionet now charges fees per transaction (fee-aware ConsensusMain). Jury
    calls run several model passes, so they get a larger time-unit allocation."""
    opts = None
    if kind == "jury":
        opts = {"leaderTimeunitsAllocation": 600, "validatorTimeunitsAllocation": 600,
                "executionBudgetPerRound": 25_000_000_000_000_000}
    est = client.estimate_transaction_fees(opts)
    return {"distribution": est["distribution"], "feeValue": est["feeValue"]}


class Run:
    def __init__(self, path):
        self.path = path
        self.s = json.load(open(path)) if os.path.exists(path) else {}
        self.s.setdefault("network", "studionet (chain 61999, https://studio.genlayer.com/api)")
        self.s.setdefault("steps", [])

    def save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w") as fh:
            json.dump(jsonable(self.s), fh, indent=1)
            fh.write("\n")

    def do(self, client, label, send):
        for st in self.s["steps"]:
            if st["step"] == label and st.get("tx") and st.get("status"):
                say(f"[skip] {label}: {st['tx']}")
                return st
        self.s["steps"] = [st for st in self.s["steps"] if st["step"] != label]
        say(f"[send] {label}")
        tx = hexs(submit(send))
        st = {"step": label, "tx": tx, "sent_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        self.s["steps"].append(st)
        self.save()
        t = wait(client, tx)
        st.update(summarize(t))
        self.save()
        say(f"  {tx} {st['status']} {st['result']} exec={st['execution']} votes={st['votes']} err={st['error']}")
        return st

    def note(self, key, value):
        self.s.setdefault("reads", {})[key] = jsonable(value)
        self.save()


def case_ref(court, cid):
    """Same derivation as relayer/src/lib/settlement.ts deriveCaseRef."""
    return f"settlement-{court.lower().replace('0x', '')[:10]}-{cid}"


def request_key(ref, bucket, overturned):
    """Same derivation as relayer/src/lib/settlement.ts deriveRequestKey."""
    return hashlib.sha256(f"settlement-bridge|v1|{ref}|{bucket}|{1 if overturned else 0}".encode()).hexdigest()


def deploy(run, client, label, path, args):
    key = label + "_address"
    if run.s.get(key):
        return run.s[key]
    code = open(path, encoding="utf-8").read()
    st = run.do(client, label, lambda: client.deploy_contract(code=code, args=args, fees=fees_for(client)))
    t = client.get_transaction(st["tx"])
    addr = (t.get("data") or {}).get("contract_address") or t.get("recipient") or t.get("to_address")
    run.s[key] = addr
    run.save()
    return addr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "docs", "live", "settlement-run.json"))
    a = ap.parse_args()
    k = keys()
    run = Run(a.out)
    cl = {r: create_client(chain=studionet, account=acct) for r, acct in k.items()}
    run.s["roles"] = {r: acct.address for r, acct in k.items()}
    for r, acct in k.items():
        if not run.s.get("funded_" + r):
            cl[r].fund_account(acct.address, 20 * WEI)
            run.s["funded_" + r] = True
    run.save()
    owner = cl["owner"]
    relayer = k["owner"].address

    court = deploy(run, owner, "deploy_settlement_court",
                   os.path.join(ROOT, "contracts", "settlement_court.py"), [relayer])
    ledger = deploy(run, owner, "deploy_reputation_ledger",
                    os.path.join(ROOT, "contracts", "reputation_ledger.py"), [relayer])
    run.s["explorer"] = {"SettlementCourt": f"{EXPLORER}/address/{court}",
                         "ReputationLedger": f"{EXPLORER}/address/{ledger}"}
    run.save()
    say("SettlementCourt", court, "ReputationLedger", ledger)

    def rd(addr, fn, args=None):
        return owner.read_contract(address=addr, function_name=fn, args=args or [])

    def w(role, label, addr, fn, args, kind="base"):
        c = cl[role]
        return run.do(c, label, lambda: c.write_contract(address=addr, function_name=fn, args=args,
                                                         fees=fees_for(c, kind)))

    pro, quiet = k["pro"].address, k["quiet"].address

    # 1. the freelancer "pro" opts in to being scored; "quiet" never does
    w("pro", "pro_opts_in", ledger, "set_participation", [True])
    run.note("pro_opted_in", rd(ledger, "is_opted_in", [pro]))
    run.note("quiet_opted_in", rd(ledger, "is_opted_in", [quiet]))

    # 2. case 1 at Tier 1 (3 jurors)
    w("claimant", "case1_open_tier1", court, "open_case",
      [TERMS_1, DELIV_1, pro, "case1-bakery-site-2026-11-23", True, True], "jury")
    run.note("case1_after_tier1", rd(court, "get_case", [1]))

    # 3. the judged freelancer appeals to Tier 2 (5 fresh jurors)
    w("pro", "case1_appeal_by_subject_tier2", court, "appeal", [1], "jury")
    run.note("case1_after_tier2", rd(court, "get_case", [1]))

    # 4. close the ladder (owner / relayer only, so neither party can foreclose the other)
    w("owner", "case1_finalize", court, "finalize", [1])
    out1 = rd(court, "get_settlement_outcome", [1])
    run.note("case1_outcome", out1)

    # 5. the bridge: carry the final outcome to the opt-in ledger, then mark it bridged
    o1 = jsonable(out1)
    ref1 = case_ref(court, 1)
    w("owner", "case1_bridge_record_outcome", ledger, "record_outcome",
      [pro, o1["bucket"], ref1, bool(o1["overturned_on_appeal"]), request_key(ref1, o1["bucket"], o1["overturned_on_appeal"])])
    w("owner", "case1_mark_bridged", court, "mark_bridged", [1, True])
    run.note("pro_scorecard", rd(ledger, "get_scorecard", [pro]))
    run.note("ledger_case1", rd(ledger, "get_case", [ref1]))

    # 6. case 2 about a freelancer who never opted in: the ledger must decline to score
    w("claimant", "case2_open_tier1", court, "open_case",
      [TERMS_2, DELIV_2, quiet, "case2-logo-pack-2026-11-23", True, True], "jury")
    w("owner", "case2_finalize", court, "finalize", [2])
    out2 = jsonable(rd(court, "get_settlement_outcome", [2]))
    run.note("case2_outcome", out2)
    ref2 = case_ref(court, 2)
    w("owner", "case2_bridge_attempt_not_opted_in", ledger, "record_outcome",
      [quiet, out2["bucket"], ref2, bool(out2["overturned_on_appeal"]), request_key(ref2, out2["bucket"], out2["overturned_on_appeal"])])
    w("owner", "case2_mark_bridged", court, "mark_bridged", [2, False])
    run.note("quiet_scorecard", rd(ledger, "get_scorecard", [quiet]))

    # 7. case 4: the full appeal ladder, Tier 1 (3) -> Tier 2 (5) -> Tier 3 (7), auto-final
    w("claimant", "case4_open_tier1", court, "open_case",
      [TERMS_4, DELIV_4, pro, "case4-menu-translation-2026-11-23", True, True], "jury")
    run.note("case4_after_tier1", rd(court, "get_case", [3]))
    w("pro", "case4_appeal_by_subject_tier2", court, "appeal", [3], "jury")
    run.note("case4_after_tier2", rd(court, "get_case", [3]))
    w("pro", "case4_appeal_by_subject_tier3", court, "appeal", [3], "jury")
    run.note("case4_after_tier3", rd(court, "get_case", [3]))
    out4 = jsonable(rd(court, "get_settlement_outcome", [3]))
    run.note("case4_outcome", out4)
    ref4 = case_ref(court, 3)
    w("owner", "case4_bridge_record_outcome", ledger, "record_outcome",
      [pro, out4["bucket"], ref4, bool(out4["overturned_on_appeal"]), request_key(ref4, out4["bucket"], out4["overturned_on_appeal"])])
    w("owner", "case4_mark_bridged", court, "mark_bridged", [3, True])
    run.note("pro_scorecard_after_case4", rd(ledger, "get_scorecard", [pro]))
    w("pro", "case4_appeal_after_final_must_fail", court, "appeal", [3], "jury")

    # 8. adversarial: an unredacted case (raw email + phone + dollar amount) must be refused
    w("claimant", "case3_unredacted_must_be_refused", court, "open_case",
      [TERMS_3, DELIV_3, "", "case3-unredacted-2026-11-23", True, True], "jury")

    run.note("court_recent", rd(court, "list_recent", [5]))
    run.note("court_config", rd(court, "get_config"))
    run.note("ledger_config", rd(ledger, "get_config"))
    run.note("ledger_recent", rd(ledger, "list_recent", [5]))
    run.s["finished_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    run.save()
    say("done")


if __name__ == "__main__":
    main()
