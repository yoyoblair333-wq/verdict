# SettlementCourt + ReputationLedger: live evidence (studionet, 2026-11-23)

Rendered by `glkit evidence` from the live-run JSON, which the run script wrote from chain data. Test-network GEN has no value; all keys are throwaway test keys.

Network: studionet (chain 61999, https://studio.genlayer.com/api)

## Contracts

| Deploy step | Address |
|---|---|
| SettlementCourt (deploy_settlement_court) | [`0xeac20A54E1DcF266555E4d41F48f7e67F092371a`](https://explorer-studio.genlayer.com/address/0xeac20A54E1DcF266555E4d41F48f7e67F092371a) |
| ReputationLedger (deploy_reputation_ledger) | [`0xc07c6a94f92EC03395C5Ab5db7519e526D3B927b`](https://explorer-studio.genlayer.com/address/0xc07c6a94f92EC03395C5Ab5db7519e526D3B927b) |

## Roles (throwaway keys)

| Role | Address |
|---|---|
| owner | `0x1E2eF607D86013dC56Ce6D10552e9DC7a8992ff7` |
| claimant | `0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A` |
| pro | `0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13` |
| quiet | `0x6bB9D922b031969dfDB4e2143B9F298254E20143` |

## Transactions

| # | Step | Tx | Status | Consensus | Leader execution | Votes | Contract error |
|---|---|---|---|---|---|---|---|
| 1 | deploy_settlement_court | [`0x834c34a4…3b9671`](https://explorer-studio.genlayer.com/tx/0x834c34a4c401941d3742a8b2ec763dbfb1f849553b08c97d47765750fd3b9671) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 2 | deploy_reputation_ledger | [`0xeb81531d…b5ae17`](https://explorer-studio.genlayer.com/tx/0xeb81531db0a346d9a83dda385c249b00e5cd8e2f90f45f3ab7fbc2d86bb5ae17) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 4, idle 1 |  |
| 3 | pro_opts_in | [`0xcde5b071…0c9e5d`](https://explorer-studio.genlayer.com/tx/0xcde5b071d9f099e55166102622317935b666382cee06ed7cda1a17cb580c9e5d) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 4 | case1_open_tier1 | [`0x2de2e0d6…2c8a48`](https://explorer-studio.genlayer.com/tx/0x2de2e0d6ae846445de1fd5a9c227a90300bcad531930002a732b0c6e892c8a48) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 5 | case1_appeal_by_subject_tier2 | [`0x8dba0a44…26d6e2`](https://explorer-studio.genlayer.com/tx/0x8dba0a445b19bda10ec9fb18ece4a471797648db3915f37992149e35a626d6e2) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 1, timeout 1 |  |
| 6 | case1_finalize | [`0xb5e8f7a3…1d1293`](https://explorer-studio.genlayer.com/tx/0xb5e8f7a3f63ef2a6b1f3e10eab953d5a82a01b96e85aa7502463ff7a3a1d1293) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 4, idle 1 |  |
| 7 | case1_bridge_record_outcome | [`0x73078c11…ce656a`](https://explorer-studio.genlayer.com/tx/0x73078c11c0abffeaf5001492b5509e8c5b8db3528a80bddb172b5542f0ce656a) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 8 | case1_mark_bridged | [`0x60b6c295…53d626`](https://explorer-studio.genlayer.com/tx/0x60b6c295381195c11e1b25463a75010c82b1ab0dd4906c687a6116e1f253d626) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 9 | case2_open_tier1 | [`0xdb13595e…3e7868`](https://explorer-studio.genlayer.com/tx/0xdb13595ebd08788292fdbc465e05a66245d48d52955fb1b095f6117eac3e7868) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 10 | case2_finalize | [`0xedd3c37b…ff8263`](https://explorer-studio.genlayer.com/tx/0xedd3c37baafc32d0ad88502812b36cc6ac27a5a9328f4ee7c6c9a912c3ff8263) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 5 |  |
| 11 | case2_bridge_attempt_not_opted_in | [`0xdc84f6a1…6082c8`](https://explorer-studio.genlayer.com/tx/0xdc84f6a1afd396fc24b9f1388f178dad9cc461ba32c72445e0759858556082c8) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 4, idle 1 |  |
| 12 | case2_mark_bridged | [`0xc1814a72…aaa8f0`](https://explorer-studio.genlayer.com/tx/0xc1814a72cb6d1cc47773f8575b7b19696eeafccbab2957287b32a0c48daaa8f0) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 4, idle 1 |  |
| 13 | case3_unredacted_must_be_refused | [`0x30eae4b0…b2bbba`](https://explorer-studio.genlayer.com/tx/0x30eae4b085139cd8797d3f8e5a431a410522b2171b3633843135a882f7b2bbba) | finalized/accepted | MAJORITY_AGREE | ERROR | agree 4, idle 1 | [REJECTED] terms are not redacted (digits); redact before submitting |
| 14 | case4_open_tier1 | [`0x54b5b9fb…42c9f8`](https://explorer-studio.genlayer.com/tx/0x54b5b9fb26b1a309603851933bb87c5046772a259cf46e9a1f6cc27bec42c9f8) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 15 | case4_appeal_by_subject_tier2 | [`0xe0d65511…7aba00`](https://explorer-studio.genlayer.com/tx/0xe0d655114cb8fd9fa12d7aa2c1ec7fd5d09e3d9361046f82ee278257717aba00) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 2 |  |
| 16 | case4_appeal_by_subject_tier3 | [`0xd671c95f…405dba`](https://explorer-studio.genlayer.com/tx/0xd671c95f430a27270857bf429494d2deab4329b30cecea59522f9083c0405dba) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 3, idle 1, timeout 1 |  |
| 17 | case4_bridge_record_outcome | [`0xf67c12b6…a8c72a`](https://explorer-studio.genlayer.com/tx/0xf67c12b6fb2cd29276643f5446485b1742cdbd5ea790b0cbedf7608e0aa8c72a) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 4, idle 1 |  |
| 18 | case4_mark_bridged | [`0x687266ac…e9daee`](https://explorer-studio.genlayer.com/tx/0x687266ace36f3cc1ade6cfbd5d16ccebfe0c15a052e597e9cbddf7e00ee9daee) | finalized/accepted | MAJORITY_AGREE | SUCCESS | agree 4, idle 1 |  |
| 19 | case4_appeal_after_final_must_fail | [`0xbc832813…894dda`](https://explorer-studio.genlayer.com/tx/0xbc832813869bcb1d258955092a537609ebe0c9ced67fbfdcc3c8f6d115894dda) | finalized/accepted | MAJORITY_AGREE | ERROR | agree 4, idle 1 | [EXPECTED] the case is final |

## State read back from the contracts

### pro_opted_in

```json
true
```

### quiet_opted_in

```json
false
```

### case1_after_tier1

```json
{
 "appeals_upheld": 1,
 "bridge_recorded": true,
 "bucket": "partial",
 "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
 "created_at": "2026-11-23T18:44:02Z",
 "deliverables": [
  "New home page, live and approved",
  "Online order form that emails the shop",
  "Mobile layout"
 ],
 "first_ruling": "PARTIAL",
 "history": [
  {
   "at": "2026-11-23T18:44:02Z",
   "jurors": 3,
   "ruling": "PARTIAL",
   "tier": 1,
   "upheld": false,
   "verdicts": [
    {
     "index": 0,
     "label": "kept"
    },
    {
     "index": 1,
     "label": "broken"
    },
    {
     "index": 2,
     "label": "kept"
    }
   ]
  },
  {
   "at": "2026-11-23T18:44:52Z",
   "jurors": 5,
   "ruling": "PARTIAL",
   "tier": 2,
   "upheld": true,
   "verdicts": [
    {
     "index": 0,
     "label": "kept"
    },
    {
     "index": 1,
     "label": "broken"
    },
    {
     "index": 2,
     "label": "kept"
    }
   ]
  }
 ],
 "id": 1,
 "jurors": 5,
 "overturned": false,
 "reason": "The jury found some deliverables kept and some broken.",
 "request_key": "case1-bakery-site-2026-11-23",
 "ruling": "PARTIAL",
 "status": "final",
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
 "subject_bridged": true,
 "terms": "Client hired [NAME] to rebuild a small bakery website for a flat fee of [AMOUNT], due by [NUMBER] weeks. Agreed scope: a new home page, an online order form that emails the shop, and a mobile layout. Freelancer account: the home page went live on time and the client approved it in writing. The order form was delivered but never sends the email; the client reported it twice and got no fix. The mobile layout was delivered and the client says it works on her phone.",
 "tier": 2,
 "updated_at": "2026-11-23T18:47:02Z",
 "verdicts": [
  {
   "index": 0,
   "label": "kept"
  },
  {
   "index": 1,
   "label": "broken"
  },
  {
   "index": 2,
   "label": "kept"
  }
 ]
}
```

### case1_after_tier2

```json
{
 "appeals_upheld": 1,
 "bridge_recorded": true,
 "bucket": "partial",
 "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
 "created_at": "2026-11-23T18:44:02Z",
 "deliverables": [
  "New home page, live and approved",
  "Online order form that emails the shop",
  "Mobile layout"
 ],
 "first_ruling": "PARTIAL",
 "history": [
  {
   "at": "2026-11-23T18:44:02Z",
   "jurors": 3,
   "ruling": "PARTIAL",
   "tier": 1,
   "upheld": false,
   "verdicts": [
    {
     "index": 0,
     "label": "kept"
    },
    {
     "index": 1,
     "label": "broken"
    },
    {
     "index": 2,
     "label": "kept"
    }
   ]
  },
  {
   "at": "2026-11-23T18:44:52Z",
   "jurors": 5,
   "ruling": "PARTIAL",
   "tier": 2,
   "upheld": true,
   "verdicts": [
    {
     "index": 0,
     "label": "kept"
    },
    {
     "index": 1,
     "label": "broken"
    },
    {
     "index": 2,
     "label": "kept"
    }
   ]
  }
 ],
 "id": 1,
 "jurors": 5,
 "overturned": false,
 "reason": "The jury found some deliverables kept and some broken.",
 "request_key": "case1-bakery-site-2026-11-23",
 "ruling": "PARTIAL",
 "status": "final",
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
 "subject_bridged": true,
 "terms": "Client hired [NAME] to rebuild a small bakery website for a flat fee of [AMOUNT], due by [NUMBER] weeks. Agreed scope: a new home page, an online order form that emails the shop, and a mobile layout. Freelancer account: the home page went live on time and the client approved it in writing. The order form was delivered but never sends the email; the client reported it twice and got no fix. The mobile layout was delivered and the client says it works on her phone.",
 "tier": 2,
 "updated_at": "2026-11-23T18:47:02Z",
 "verdicts": [
  {
   "index": 0,
   "label": "kept"
  },
  {
   "index": 1,
   "label": "broken"
  },
  {
   "index": 2,
   "label": "kept"
  }
 ]
}
```

### case1_outcome

```json
{
 "bridgeable": false,
 "bucket": "partial",
 "final": true,
 "id": 1,
 "overturned_on_appeal": false,
 "ruling": "PARTIAL",
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13"
}
```

### pro_scorecard

```json
{
 "address": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
 "appeals_overturned": 0,
 "decided_cases": 1,
 "first_seen": "2026-11-23T18:46:47Z",
 "fulfilled": 0,
 "last_seen": "2026-11-23T18:46:47Z",
 "not_fulfilled": 0,
 "opted_in": true,
 "partial": 1,
 "score": 50,
 "total_cases": 1,
 "undecided": 0
}
```

### ledger_case1

```json
{
 "bucket": "partial",
 "case_ref": "settlement-eac20a54e1-1",
 "overturned": false,
 "recorded": true,
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13"
}
```

### case2_outcome

```json
{
 "bridgeable": false,
 "bucket": "fulfilled",
 "final": true,
 "id": 2,
 "overturned_on_appeal": false,
 "ruling": "FULFILLED",
 "subject": "0x6bB9D922b031969dfDB4e2143B9F298254E20143"
}
```

### quiet_scorecard

```json
{
 "address": "0x6bB9D922b031969dfDB4e2143B9F298254E20143",
 "appeals_overturned": 0,
 "decided_cases": 0,
 "first_seen": "",
 "fulfilled": 0,
 "last_seen": "",
 "not_fulfilled": 0,
 "opted_in": false,
 "partial": 0,
 "score": 0,
 "total_cases": 0,
 "undecided": 0
}
```

### court_recent

```json
[
 {
  "appeals_upheld": 2,
  "bridge_recorded": true,
  "bucket": "not_fulfilled",
  "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
  "created_at": "2026-11-23T18:51:03Z",
  "deliverables": [
   "Spanish translation of the menu",
   "Proofread of the printed menu"
  ],
  "first_ruling": "NOT_FULFILLED",
  "history": [
   {
    "at": "2026-11-23T18:51:03Z",
    "jurors": 3,
    "ruling": "NOT_FULFILLED",
    "tier": 1,
    "upheld": false,
    "verdicts": [
     {
      "index": 0,
      "label": "broken"
     },
     {
      "index": 1,
      "label": "broken"
     }
    ]
   },
   {
    "at": "2026-11-23T18:51:39Z",
    "jurors": 5,
    "ruling": "NOT_FULFILLED",
    "tier": 2,
    "upheld": true,
    "verdicts": [
     {
      "index": 0,
      "label": "broken"
     },
     {
      "index": 1,
      "label": "broken"
     }
    ]
   },
   {
    "at": "2026-11-23T18:52:28Z",
    "jurors": 7,
    "ruling": "NOT_FULFILLED",
    "tier": 3,
    "upheld": true,
    "verdicts": [
     {
      "index": 0,
      "label": "broken"
     },
     {
      "index": 1,
      "label": "broken"
     }
    ]
   }
  ],
  "id": 3,
  "jurors": 7,
  "overturned": false,
  "reason": "The jury found no judged deliverable was kept.",
  "request_key": "case4-menu-translation-2026-11-23",
  "ruling": "NOT_FULFILLED",
  "status": "final",
  "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
  "subject_bridged": true,
  "terms": "Client paid [NAME] a deposit of [AMOUNT] to translate a restaurant menu into Spanish and to proofread the printed version before it went to the printer. Freelancer account: the translation was never sent; after the deadline passed the freelancer said they were too busy and stopped replying. The client had the menu translated by someone else and never received a proofread either. The freelancer does not dispute that nothing was delivered.",
  "tier": 3,
  "updated_at": "2026-11-23T18:53:52Z",
  "verdicts": [
   {
    "index": 0,
    "label": "broken"
   },
   {
    "index": 1,
    "label": "broken"
   }
  ]
 },
 {
  "appeals_upheld": 0,
  "bridge_recorded": false,
  "bucket": "fulfilled",
  "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
  "created_at": "2026-11-23T18:47:17Z",
  "deliverables": [
   "Three logo concepts",
   "One round of revisions",
   "Final vector and transparent image files"
  ],
  "first_ruling": "FULFILLED",
  "history": [
   {
    "at": "2026-11-23T18:47:17Z",
    "jurors": 3,
    "ruling": "FULFILLED",
    "tier": 1,
    "upheld": false,
    "verdicts": [
     {
      "index": 0,
      "label": "kept"
     },
     {
      "index": 1,
      "label": "kept"
     },
     {
      "index": 2,
      "label": "kept"
     }
    ]
   }
  ],
  "id": 2,
  "jurors": 3,
  "overturned": false,
  "reason": "The jury found every judged deliverable was kept.",
  "request_key": "case2-logo-pack-2026-11-23",
  "ruling": "FULFILLED",
  "status": "final",
  "subject": "0x6bB9D922b031969dfDB4e2143B9F298254E20143",
  "subject_bridged": true,
  "terms": "Client paid [AMOUNT] for a logo package from [NAME]. Agreed scope: three logo concepts, one round of revisions on the chosen concept, and final files in vector and transparent image formats. Both sides agree all three concepts arrived, the revision was done the same week, and the final files were delivered and opened without problems. The client has no complaint and is asking for a record only.",
  "tier": 1,
  "updated_at": "2026-11-23T18:48:18Z",
  "verdicts": [
   {
    "index": 0,
    "label": "kept"
   },
   {
    "index": 1,
    "label": "kept"
   },
   {
    "index": 2,
    "label": "kept"
   }
  ]
 },
 {
  "appeals_upheld": 1,
  "bridge_recorded": true,
  "bucket": "partial",
  "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
  "created_at": "2026-11-23T18:44:02Z",
  "deliverables": [
   "New home page, live and approved",
   "Online order form that emails the shop",
   "Mobile layout"
  ],
  "first_ruling": "PARTIAL",
  "history": [
   {
    "at": "2026-11-23T18:44:02Z",
    "jurors": 3,
    "ruling": "PARTIAL",
    "tier": 1,
    "upheld": false,
    "verdicts": [
     {
      "index": 0,
      "label": "kept"
     },
     {
      "index": 1,
      "label": "broken"
     },
     {
      "index": 2,
      "label": "kept"
     }
    ]
   },
   {
    "at": "2026-11-23T18:44:52Z",
    "jurors": 5,
    "ruling": "PARTIAL",
    "tier": 2,
    "upheld": true,
    "verdicts": [
     {
      "index": 0,
      "label": "kept"
     },
     {
      "index": 1,
      "label": "broken"
     },
     {
      "index": 2,
      "label": "kept"
     }
    ]
   }
  ],
  "id": 1,
  "jurors": 5,
  "overturned": false,
  "reason": "The jury found some deliverables kept and some broken.",
  "request_key": "case1-bakery-site-2026-11-23",
  "ruling": "PARTIAL",
  "status": "final",
  "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
  "subject_bridged": true,
  "terms": "Client hired [NAME] to rebuild a small bakery website for a flat fee of [AMOUNT], due by [NUMBER] weeks. Agreed scope: a new home page, an online order form that emails the shop, and a mobile layout. Freelancer account: the home page went live on time and the client approved it in writing. The order form was delivered but never sends the email; the client reported it twice and got no fix. The mobile layout was delivered and the client says it works on her phone.",
  "tier": 2,
  "updated_at": "2026-11-23T18:47:02Z",
  "verdicts": [
   {
    "index": 0,
    "label": "kept"
   },
   {
    "index": 1,
    "label": "broken"
   },
   {
    "index": 2,
    "label": "kept"
   }
  ]
 }
]
```

### court_config

```json
{
 "deliverable_labels": [
  "kept",
  "broken",
  "disputed"
 ],
 "juror_names": [
  "Devin",
  "Noor",
  "Sol",
  "Wren",
  "Gage",
  "Pax",
  "Juno"
 ],
 "labels": [
  "FULFILLED",
  "PARTIAL",
  "NOT_FULFILLED",
  "UNDECIDED"
 ],
 "max_deliverables": 8,
 "max_terms_chars": 1200,
 "next_id": 4,
 "owner": "0x1E2eF607D86013dC56Ce6D10552e9DC7a8992ff7",
 "paused": false,
 "placeholders": [
  "[LINK]",
  "[NUMBER]",
  "[AMOUNT]",
  "[EMAIL]",
  "[HANDLE]",
  "[NAME]"
 ],
 "relayer": "0x1E2eF607D86013dC56Ce6D10552e9DC7a8992ff7",
 "ruling_bucket": {
  "FULFILLED": "fulfilled",
  "NOT_FULFILLED": "not_fulfilled",
  "PARTIAL": "partial",
  "UNDECIDED": "undecided"
 },
 "schema": "verdict.settlement-court.v1",
 "tier_jurors": {
  "1": 3,
  "2": 5,
  "3": 7
 }
}
```

### ledger_config

```json
{
 "outcomes": [
  "fulfilled",
  "partial",
  "not_fulfilled",
  "undecided"
 ],
 "owner": "0x1E2eF607D86013dC56Ce6D10552e9DC7a8992ff7",
 "paused": false,
 "relayer": "0x1E2eF607D86013dC56Ce6D10552e9DC7a8992ff7",
 "schema": "verdict.reputation-ledger.v1",
 "subjects": 1
}
```

### ledger_recent

```json
[
 {
  "address": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
  "appeals_overturned": 0,
  "decided_cases": 2,
  "first_seen": "2026-11-23T18:46:47Z",
  "fulfilled": 0,
  "last_seen": "2026-11-23T18:53:39Z",
  "not_fulfilled": 1,
  "partial": 1,
  "score": 25,
  "total_cases": 2,
  "undecided": 0
 }
]
```

### case4_after_tier1

```json
{
 "appeals_upheld": 0,
 "bridge_recorded": false,
 "bucket": "not_fulfilled",
 "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
 "created_at": "2026-11-23T18:51:03Z",
 "deliverables": [
  "Spanish translation of the menu",
  "Proofread of the printed menu"
 ],
 "first_ruling": "NOT_FULFILLED",
 "history": [
  {
   "at": "2026-11-23T18:51:03Z",
   "jurors": 3,
   "ruling": "NOT_FULFILLED",
   "tier": 1,
   "upheld": false,
   "verdicts": [
    {
     "index": 0,
     "label": "broken"
    },
    {
     "index": 1,
     "label": "broken"
    }
   ]
  }
 ],
 "id": 3,
 "jurors": 3,
 "overturned": false,
 "reason": "The jury found no judged deliverable was kept.",
 "request_key": "case4-menu-translation-2026-11-23",
 "ruling": "NOT_FULFILLED",
 "status": "judged",
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
 "subject_bridged": false,
 "terms": "Client paid [NAME] a deposit of [AMOUNT] to translate a restaurant menu into Spanish and to proofread the printed version before it went to the printer. Freelancer account: the translation was never sent; after the deadline passed the freelancer said they were too busy and stopped replying. The client had the menu translated by someone else and never received a proofread either. The freelancer does not dispute that nothing was delivered.",
 "tier": 1,
 "updated_at": "2026-11-23T18:51:03Z",
 "verdicts": [
  {
   "index": 0,
   "label": "broken"
  },
  {
   "index": 1,
   "label": "broken"
  }
 ]
}
```

### case4_after_tier2

```json
{
 "appeals_upheld": 1,
 "bridge_recorded": false,
 "bucket": "not_fulfilled",
 "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
 "created_at": "2026-11-23T18:51:03Z",
 "deliverables": [
  "Spanish translation of the menu",
  "Proofread of the printed menu"
 ],
 "first_ruling": "NOT_FULFILLED",
 "history": [
  {
   "at": "2026-11-23T18:51:03Z",
   "jurors": 3,
   "ruling": "NOT_FULFILLED",
   "tier": 1,
   "upheld": false,
   "verdicts": [
    {
     "index": 0,
     "label": "broken"
    },
    {
     "index": 1,
     "label": "broken"
    }
   ]
  },
  {
   "at": "2026-11-23T18:51:39Z",
   "jurors": 5,
   "ruling": "NOT_FULFILLED",
   "tier": 2,
   "upheld": true,
   "verdicts": [
    {
     "index": 0,
     "label": "broken"
    },
    {
     "index": 1,
     "label": "broken"
    }
   ]
  }
 ],
 "id": 3,
 "jurors": 5,
 "overturned": false,
 "reason": "The jury found no judged deliverable was kept.",
 "request_key": "case4-menu-translation-2026-11-23",
 "ruling": "NOT_FULFILLED",
 "status": "judged",
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
 "subject_bridged": false,
 "terms": "Client paid [NAME] a deposit of [AMOUNT] to translate a restaurant menu into Spanish and to proofread the printed version before it went to the printer. Freelancer account: the translation was never sent; after the deadline passed the freelancer said they were too busy and stopped replying. The client had the menu translated by someone else and never received a proofread either. The freelancer does not dispute that nothing was delivered.",
 "tier": 2,
 "updated_at": "2026-11-23T18:51:39Z",
 "verdicts": [
  {
   "index": 0,
   "label": "broken"
  },
  {
   "index": 1,
   "label": "broken"
  }
 ]
}
```

### case4_after_tier3

```json
{
 "appeals_upheld": 2,
 "bridge_recorded": false,
 "bucket": "not_fulfilled",
 "claimant": "0xe2FaCc2071aEB45d045706b07bad15F7201CdB2A",
 "created_at": "2026-11-23T18:51:03Z",
 "deliverables": [
  "Spanish translation of the menu",
  "Proofread of the printed menu"
 ],
 "first_ruling": "NOT_FULFILLED",
 "history": [
  {
   "at": "2026-11-23T18:51:03Z",
   "jurors": 3,
   "ruling": "NOT_FULFILLED",
   "tier": 1,
   "upheld": false,
   "verdicts": [
    {
     "index": 0,
     "label": "broken"
    },
    {
     "index": 1,
     "label": "broken"
    }
   ]
  },
  {
   "at": "2026-11-23T18:51:39Z",
   "jurors": 5,
   "ruling": "NOT_FULFILLED",
   "tier": 2,
   "upheld": true,
   "verdicts": [
    {
     "index": 0,
     "label": "broken"
    },
    {
     "index": 1,
     "label": "broken"
    }
   ]
  },
  {
   "at": "2026-11-23T18:52:28Z",
   "jurors": 7,
   "ruling": "NOT_FULFILLED",
   "tier": 3,
   "upheld": true,
   "verdicts": [
    {
     "index": 0,
     "label": "broken"
    },
    {
     "index": 1,
     "label": "broken"
    }
   ]
  }
 ],
 "id": 3,
 "jurors": 7,
 "overturned": false,
 "reason": "The jury found no judged deliverable was kept.",
 "request_key": "case4-menu-translation-2026-11-23",
 "ruling": "NOT_FULFILLED",
 "status": "final",
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
 "subject_bridged": false,
 "terms": "Client paid [NAME] a deposit of [AMOUNT] to translate a restaurant menu into Spanish and to proofread the printed version before it went to the printer. Freelancer account: the translation was never sent; after the deadline passed the freelancer said they were too busy and stopped replying. The client had the menu translated by someone else and never received a proofread either. The freelancer does not dispute that nothing was delivered.",
 "tier": 3,
 "updated_at": "2026-11-23T18:52:28Z",
 "verdicts": [
  {
   "index": 0,
   "label": "broken"
  },
  {
   "index": 1,
   "label": "broken"
  }
 ]
}
```

### case4_outcome

```json
{
 "bridgeable": true,
 "bucket": "not_fulfilled",
 "final": true,
 "id": 3,
 "overturned_on_appeal": false,
 "ruling": "NOT_FULFILLED",
 "subject": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13"
}
```

### pro_scorecard_after_case4

```json
{
 "address": "0x4BAFF3B48319eb372a6057f79B1Ef46D954cBB13",
 "appeals_overturned": 0,
 "decided_cases": 2,
 "first_seen": "2026-11-23T18:46:47Z",
 "fulfilled": 0,
 "last_seen": "2026-11-23T18:53:39Z",
 "not_fulfilled": 1,
 "opted_in": true,
 "partial": 1,
 "score": 25,
 "total_cases": 2,
 "undecided": 0
}
```

## Run metadata

```json
{
 "explorer": {
  "SettlementCourt": "https://explorer-studio.genlayer.com/address/0xeac20A54E1DcF266555E4d41F48f7e67F092371a",
  "ReputationLedger": "https://explorer-studio.genlayer.com/address/0xc07c6a94f92EC03395C5Ab5db7519e526D3B927b"
 }
}
```

Run finished at 2026-11-23T18:54:26Z.
