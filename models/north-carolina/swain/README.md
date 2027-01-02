# Swain County, North-Carolina — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `north-carolina-swain-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census refs: 8 · index entries: 8 · sculpt scripts: 2 · canonical packaged scripts/models: 2 · packages built: 2 · package failures: 0 · census refs without sculpt: 6
- Index counts: `{"entries": 8, "finished": 1, "held": 1, "queued": 0, "unmatched": 6, "publishableRefs": 1}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [76000162](76000162/README.md) | Hall Cabin | Fontana | `bb0445ef-2a25-4e43-a75c-c6de9834fe3d` | held | HELD | 2.8 |
| [76000163](76000163/README.md) | Oconaluftee Baptist Church | Cherokee | `61a80993-ff69-4703-8c28-87f14fbfc263` | finished | PASS | 3.6 |

## Census refs without a sculpt script yet

- 12000515 Clingmans Dome Observation Tower — status unmatched, held: structure: tier S, never forced into a building footprint
- 16000808 Mingus Mill — status unmatched, held: no Overture candidates in matches extract for NRHP point (Mingus Mill extant in GSMNP)
- 16000809 Oconaluftee Ranger Station — status unmatched, held: no Overture candidates in matches extract for NRHP point (Oconaluftee Ranger Station extant)
- 79001752 Swain County Courthouse — status unmatched, held: top candidate d22a4d0e score 39.6 is a 121.6m2 strip, one of six adjacent strips (94-362m2) tiling a Main St row/fragment set; explicitly rejected as wrong/fragmented nearest, courthouse footprint not in top candidates, needs rematch east of NRHP point
- 83001919 Frye-Randolph House and Fryemont Inn — status unmatched, held: nearest candidate 101.7m score 0.0; no defensible footprint for Frye-Randolph House/Fryemont Inn pair in extract
- 91000340 Hyatt, Abel, House — status unmatched, held: no Overture candidates in matches extract for NRHP point
