# Essex County, Vermont — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `vermont-essex-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 9 · sculpt scripts: 3 · packages built: 3 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 9, "finished": 3, "held": 0, "queued": 0, "unmatched": 6, "publishableRefs": 3}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [14000601](14000601/README.md) | U.S. Inspection Station--Canaan, Vermont | Canaan | `870f4127-d904-4058-9f9c-ee6c78a1f3a1` | finished | PASS | 3.9 |
| [14000602](14000602/README.md) | U.S. Inspection Station--Beecher Falls, Vermont | Canaan | `9b7231a6-8ec9-4b0b-804e-b10541570d73` | finished | PASS | 3.6 |
| [80000332](80000332/README.md) | Jacobs Stand | Canaan | `9413264a-a9a0-4cd7-ab6c-77076f1c627e` | finished | PASS | 3.5 |

## Census refs without a sculpt script yet

- 01001285 Maidstone State Park — status unmatched, held: district: 13 contributing buildings; no single building footprint assigned (district-contributing modelling later)
- 14000603 U.S. Inspection Station--Norton, Vermont — status unmatched, held: building with no defensible footprint in supplied Overture extract: NRHP point longitude -125.794 is invalid for Vermont (lat 45.010 at Norton/VT 147) and no candidate was returned; not forced. Nomination Text read (1.5-story brick centre + clapboard garage wings) for a future rematch once the point/Overture coverage is fixed.
- 79000275 Island Pond Historic District — status unmatched, held: district: 69 contributing buildings; point-in-footprint candidate 369b430f is one contributing building, not the district; no single footprint assigned
- 80000331 Guildhall Village Historic District — status unmatched, held: district: 20 contributing buildings; candidates are individual village buildings (e.g. Guildhall Public Library), not the district; no single footprint assigned
- 91001605 Bloomfield--Nulhegan River Route 102 Bridge — status unmatched, held: structure: tier S, never forced into a building footprint
- 95000294 Hibbard, Judge David, Homestead — status unmatched, held: district/homestead complex: 4 contributing buildings; named candidate a9ed6b5f is the main house only, not assigned as the district footprint
