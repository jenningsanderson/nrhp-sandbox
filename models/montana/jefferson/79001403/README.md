---
nrhp_ref: '79001403'
nrhp_refs_all:
- '79001403'
name: Boulder Hot Springs Hotel
state: montana
county: Jefferson
county_slug: jefferson
city: Boulder
address: SE of Boulder on MT 281
gers_id: 9f22a359-8f0a-4d8b-bdfd-435c032e6d83
status: finished
publishable: true
held_reason: null
lon: -112.0951123
lat: 46.199635
eave_height_m: 5.8
total_height_m: 16.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001403
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Microsoft ML footprint 91.5x61.8m / 2623m2 diagonal merged band (hotel +
    bathhouse + grounds, ML height 5.8m). Model is ~48m evidence form E-W centered in polygon; polygon
    extent/rotation not trusted. Bath house, plunge, barn/stables contributing but not modeled.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001403.py
model_file: models/montana/jefferson/models-by-gers/9f22a359-8f0a-4d8b-bdfd-435c032e6d83.gltf
index: models/montana/jefferson/index.yaml
---

# 79001403 — Boulder Hot Springs Hotel

SE of Boulder on MT 281, Boulder, Jefferson County, Montana.

Status **finished**. GERS `9f22a359-8f0a-4d8b-bdfd-435c032e6d83`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001403.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The east side contains four gables with four, two, two and four windows showing on the third floor
- four story bell tower with squared pointed spire roof and balconies at each of the windows
- The main floor is surrounded on the north and east sides by a long veranda
- In 1909 and 1910 a second structure was erected to the east
- curving the dormers and capping the end walls in pressed iron coping
- Both structures were stuccoed in a course dashed pattern

## Footprint mismatch

MAJOR: Microsoft ML footprint 91.5x61.8m / 2623m2 diagonal merged band (hotel + bathhouse + grounds, ML height 5.8m). Model is ~48m evidence form E-W centered in polygon; polygon extent/rotation not trusted. Bath house, plunge, barn/stables contributing but not modeled.

## Gaps

- Orientation conflict: nomination text east/west (tower NW corner, 1910 wing east, four gables east) appears systematically mirrored vs photo captions (pp.3,9 north+east; p.5 north+west) and compositions; model follows captions/photos (original east, tower NE corner of original, 1910 wing west) - needs coordinator/field check
- Modeled 1910 stucco form, not 1890s white clapboard pointed-spire form
- Interior courtyard/fountain between blocks not modeled; L-plan simplified to two blocks + tower
- Heights estimated from photo proportion (eave 10.5, dome 16.9; flagpole to ~18.5 excluded from total)
- Rear/south fenestration inferred
- Bath house, plunge, barn, stables, corral not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
