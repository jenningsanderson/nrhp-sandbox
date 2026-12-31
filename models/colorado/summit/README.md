# Summit County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-summit-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 5
- Index counts: `{"entries": 8, "finished": 0, "held": 3, "queued": 1, "unmatched": 4, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [06001239](06001239/README.md) | Montezuma Schoolhouse | Montezuma | `a8251b06-ccc4-49db-bfe3-2bd488fec54d` | held | HELD | 3.1 |
| [83001333](83001333/README.md) | Frisco Schoolhouse | Frisco | `65b6eff6-cb7c-48b1-9e66-33a4825a71f9` | held | HELD | 3.1 |
| [85001059](85001059/README.md) | Wildhack's Grocery Store-Post Office | Frisco | `25e8064c-8c16-4333-8184-890750cf9ced` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 10000036 Soda Creek Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011589 The Bunk House Lodge — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
- 14000422 Masonic Placer Cemetery-Valley Brook Cemetery — status unmatched, held: site: tier S, never forced into a building footprint
- 80000927 Breckenridge Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85001402 Slate Creek Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
