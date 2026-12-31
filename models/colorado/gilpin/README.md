# Gilpin County, Colorado — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `colorado-gilpin-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 8 · sculpt scripts: 5 · packages built: 5 · package failures: 0 · census refs without sculpt: 3
- Index counts: `{"entries": 8, "finished": 0, "held": 5, "queued": 1, "unmatched": 2, "publishableRefs": 0}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [100002289](100002289/README.md) | Bain Cabin | Rollinsville | `161d4387-3e02-4e09-8be3-a3a2b1d3e1be` | held | HELD | 2.8 |
| [11000903](11000903/README.md) | Russell Gulch I.O.O.F. Hall No. 47--Wagner and Askew | Russell Gulch | `a0eb6eeb-30d6-4838-9df3-a433dca93e9a` | held | HELD | 3.2 |
| [73000474](73000474/README.md) | Central City Opera House | Central City | `794baa8a-f305-41a3-bf92-e8ad64552c25` | held | HELD | 2.1 |
| [73000475](73000475/README.md) | Teller House | Central City | `7cc4f355-56b3-4172-a658-c7497cf1a449` | held | HELD | 2.4 |
| [80000901](80000901/README.md) | Winks Panorama | Pinecliffe | `a059dae7-11dc-4f97-acae-f534c3bcf1e5` | held | HELD | 2.9 |

## Census refs without a sculpt script yet

- 100005981 Frontenac and Aduddell Mine Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 13001035 Winks Panorama (Boundary Increase) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000246 William's Stables — status queued, held: matched strong candidate, sculpt queued (wave continues); identity/evidence check at sculpt time
