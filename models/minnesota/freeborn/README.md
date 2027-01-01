# Freeborn County, Minnesota — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `minnesota-freeborn-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 2
- Index counts: `{"entries": 8, "finished": 1, "held": 5, "queued": 0, "unmatched": 2, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [82002954](82002954/README.md) | Chicago, Milwaukee, St. Paul and Pacific Railroad Depot | Albert Lea | `d58b9b9f-6e84-42f8-8014-0ea09e40a09b` | held | HELD | 3.2 |
| [84001412](84001412/README.md) | Albert Lea City Hall | Albert Lea | `288ac0b5-6e09-4944-9419-d3dde1579f06` | held | HELD | 2.9 |
| [86000479](86000479/README.md) | Lodge Zare Zapadu No. 44 | Hayward | `28580794-ff4e-4664-8003-a36baa3c5ea7` | finished | PASS | 3.7 |
| [86000480](86000480/README.md) | Clarks Grove Cooperative Creamery | Clarks Grove | `9bcced57-64da-4fbe-939d-8e922b8aa18a` | held | HELD | 3.2 |
| [86000481](86000481/README.md) | Paine, H. A., House | Albert Lea | `88ba3b8e-6eae-4802-a013-dc63c8c571d6` | held | HELD | 2.8 |
| [86001332](86001332/README.md) | Wedge, Dr. Albert C., House | Albert Lea | `5e7448d0-5aca-4b96-b822-0da8ae3e3001` | held | HELD | 3.2 |

## Census refs without a sculpt script yet

- 03001337 Albert Lea Commercial Historic District (Boundary Increase and Decrease) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 87001214 Albert Lea Commercial Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
