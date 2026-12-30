# Kittitas County, Washington — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `washington-kittitas-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 23 · sculpt scripts: 8 · packages built: 8 · package failures: 0 · census refs without sculpt: 15
- Index counts: `{"entries": 23, "finished": 8, "held": 0, "queued": 0, "unmatched": 15, "publishableRefs": 8}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [73001881](73001881/README.md) | Northwestern Improvement Company Store | Roslyn | `fe0147f2-23fd-417d-a7b6-5a1487496580` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.72 / 3.7 / 3.26 / 3.66 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.02 / 3.7 / 3.26 / 3.78 (footprint/massing/roof/facade/identity/mean)'}] |
| [74001964](74001964/README.md) | Salmon la Sac Guard Station | Cle Elum | `02c6b1b7-85fd-4b08-96b9-de6b17ef346d` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.33 / 3.7 / 4.98 / 3.92 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.63 / 3.7 / 4.98 / 4.04 (footprint/massing/roof/facade/identity/mean)'}] |
| [76001896](76001896/README.md) | Washington State Normal School Building | Ellensburg | `f47a9691-2652-4284-969a-fcea4c27ada4` | finished | PASS | [{'label': 'Judge table', 'scores': '3.7 / 3.6 / 3.85 / 3.7 / 4.44 / 3.86 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.8 / 3.8 / 4.15 / 3.7 / 4.44 / 3.98 (footprint/massing/roof/facade/identity/mean)'}] |
| [77001343](77001343/README.md) | Thorp Mill | Thorp | `0fa214cb-60d2-4232-9033-2d0f9cb54fef` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.2 / 3.7 / 3.12 / 3.52 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.5 / 3.7 / 3.12 / 3.64 (footprint/massing/roof/facade/identity/mean)'}] |
| [86000957](86000957/README.md) | Ramsay House | Ellensburg | `db9f9674-355b-4e11-a07e-5502563e053d` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.85 / 3.7 / 4.23 / 3.88 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 4.15 / 3.7 / 4.23 / 4.0 (footprint/massing/roof/facade/identity/mean)'}] |
| [89000210](89000210/README.md) | Milwaukee Road Bunkhouse | South Cle Elum | `18dcf854-db68-4c9f-ba7b-4641e51a2025` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 3.9 / 3.73 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 3.9 / 3.85 (footprint/massing/roof/facade/identity/mean)'}] |
| [92001582](92001582/README.md) | Chicago, Milwaukee, St. Paul & Pacific Railroad--Kittitas Depot | Kittitas | `d0c2be0f-97bd-4d4d-8494-ccb3d4d49c5d` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.46 / 3.7 / 4.09 / 3.77 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.76 / 3.7 / 4.09 / 3.89 (footprint/massing/roof/facade/identity/mean)'}] |
| [92001585](92001585/README.md) | Shoudy House | Ellensburg | `44b430d7-bb40-413d-8ddc-bfe26caa4781` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.6 / 3.59 / 3.7 / 4.77 / 3.93 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.1 / 3.8 / 3.89 / 3.7 / 4.77 / 4.05 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 03000305  — status unmatched, held: —
- 09000541  — status unmatched, held: —
- 71000878  — status unmatched, held: —
- 74001965  — status unmatched, held: —
- 77001341  — status unmatched, held: —
- 77001342  — status unmatched, held: —
- 78002760  — status unmatched, held: —
- 79002545  — status unmatched, held: —
- 80004005  — status unmatched, held: —
- 82004258  — status unmatched, held: —
- 87000722  — status unmatched, held: —
- 91001438  — status unmatched, held: —
- 95000627  — status unmatched, held: —
- 97001079  — status unmatched, held: —
- 98001594  — status unmatched, held: —
