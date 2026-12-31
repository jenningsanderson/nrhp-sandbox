# Crook County, Wyoming — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `wyoming-crook-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 10 · sculpt scripts: 4 · packages built: 4 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 10, "finished": 1, "held": 3, "queued": 0, "unmatched": 6, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [00000853](00000853/README.md) | Entrance Station--Devils Tower National Monument | Devils Tower | `a9c63ecd-0892-46f4-8f45-617a169a3b15` | finished | PASS | 3.5 |
| [84003660](84003660/README.md) | Sundance State Bank | Sundance | `60c4db55-cfa4-4664-b2de-d17e35105bdb` | held | HELD | 3.2 |
| [85003099](85003099/README.md) | Sundance School | Sundance | `321ab27e-afd3-404e-8332-27eb32503c67` | held | HELD | 3.1 |
| [91000435](91000435/README.md) | Wyoming Mercantile | Aladdin | `54aba1f1-e3c2-4d2e-b4f3-4345d169cf2d` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 00000852 Old Headquarters Area Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 00000854 Entrance Road--Devils Tower National Monument — status unmatched, held: structure: tier S, never forced into a building footprint
- 00000855 Tower Ladder--Devils Tower National Monument — status unmatched, held: structure: tier S, never forced into a building footprint
- 73001929 Inyan Kara Mountain — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 85000419 DXN Bridge over Missouri River — status unmatched, held: structure: tier S, never forced into a building footprint
- 97000227 Ranch A — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
