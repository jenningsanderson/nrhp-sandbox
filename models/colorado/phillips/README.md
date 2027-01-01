# Phillips County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-phillips-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 4 · census refs without sculpt: 6
- Index counts: `{"entries": 10, "finished": 1, "held": 3, "queued": 0, "unmatched": 6, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000323](00000323/README.md) | Reimer--Smith Oil Station | Holyoke | `4d6b7ce9-f920-430f-8518-0b769c6259af` | finished | PASS | 3.7 |
| [02000263](02000263/README.md) | Shirley Hotel | Haxtun | `a6f50944-ed25-428e-a155-950ad1437764` | held | HELD | 2.9 |
| [07001306](07001306/README.md) | Phillips County Courthouse | Holyoke | `07122744-1bb0-4806-b38f-82c5ef9e2e87` | held | HELD | 3.3 |
| [86001454](86001454/README.md) | First National Bank of Haxtun | Haxtun | `a6f50944-ed25-428e-a155-950ad1437764` | held | HELD | 2.6 |

## Census refs without a sculpt script yet

- 13000873 Hargreaves Homestead Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000874 Millage Farm Rural Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13000960 Evergreen Corner Rural Historic District — status unmatched, held: no candidate footprint within 300m of NRHP point
- 15001010 Harms Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 15001011 Oltjenbruns Farm — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 88000170 Heginbotham, W. E., House — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
