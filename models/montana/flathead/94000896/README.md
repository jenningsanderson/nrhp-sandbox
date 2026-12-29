---
nrhp_ref: '94000896'
nrhp_refs_all:
- '94000896'
name: Kalispell Flour Mill
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 506 W. Center St.
gers_id: 4c1a625f-2424-41f1-aca9-0279873ed62e
status: finished
publishable: true
held_reason: null
lon: -114.3220801
lat: 48.197539
eave_height_m: 16.0
total_height_m: 27.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000896
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR/COMPLEX: matched footprint (18.4x23.6m wavy merged outline) is only the six-tank
    cluster; contributing one-story brick office/warehouses/mill west of tanks are outside footprint and
    NOT modelled. Tank array 2x3 at text diameter/height sits inside footprint with margin; footprint
    likely includes apron/modern connections. Overture height 16m rejected vs text 85ft.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000896.py
model_file: models/montana/flathead/models-by-gers/4c1a625f-2424-41f1-aca9-0279873ed62e.gltf
index: models/montana/flathead/index.yaml
---

# 94000896 — Kalispell Flour Mill

506 W. Center St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `4c1a625f-2424-41f1-aca9-0279873ed62e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000896.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The six reinforced concrete storage tanks, built in 1909, dominate the site
- Each tank is approximately 24' in diameter and 85' high
- The bins are circular
- buildings to the west of the concrete elevators include
- The one-story brick buildings have little ornamentation except for some corbelling
- six 80'-high grain elevators, built in 1909

## Footprint mismatch

MAJOR/COMPLEX: matched footprint (18.4x23.6m wavy merged outline) is only the six-tank cluster; contributing one-story brick office/warehouses/mill west of tanks are outside footprint and NOT modelled. Tank array 2x3 at text diameter/height sits inside footprint with margin; footprint likely includes apron/modern connections. Overture height 16m rejected vs text 85ft.

## Gaps

- Contributing brick buildings west outside footprint not modelled (complex; matched footprint is tanks only)
- Text height conflict: S7 85ft vs S8 80ft; used 85ft (25.9m)
- Headhouse/gallery height estimated from photos (total 27.9m)
- Modern metal tanks, leg towers, fertilizer plant and 1980s steel tanks excluded as non-historic
- Exact tank centre spacing inferred from footprint+photos; text gives diameter only
- Model file large (508KB) due to six cylinders; segments reduced 28->16 in iteration 3

## Judge / review summary

_No judge/review summary recorded in index.yaml._
