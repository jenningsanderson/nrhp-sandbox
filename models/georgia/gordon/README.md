# Gordon County, Georgia — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `georgia-gordon-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 5 · sculpt scripts: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 5, "finished": 0, "held": 2, "queued": 0, "unmatched": 3, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02001414](02001414/README.md) | Taylor, William, House | Resaca | `6e6bf292-9b1e-4644-a99f-c3664bf0b53a` | held | HELD | [{'label': 'Final', 'scores': '3/3/3/3/2 = 2.8'}] |
| [82002422](82002422/README.md) | Calhoun Depot | Calhoun | `4fdcfb65-c061-4521-9b61-5e2ec003e6fb` | held | HELD | [{'label': 'Final', 'scores': '3/2/3/3/4 = 3.0'}] |

## Census refs without a sculpt script yet

- 11000332 Calhoun Downtown Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000869 New Echota — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 76000636 Freeman-Hurt House — status unmatched, held: top is outbuilding, larger mismatch main house
