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
lon: -112.09518855172414
lat: 46.19955565517241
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
anchor:
  lon: -112.09518855172414
  lat: 46.19955565517241
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001d0000005664744012065cc0e0f42ede8f1947408736001b10065cc0f850a2258f194740c8258e3c10065cc0b62dca6c901947408940f50f22065cc0772b4b7496194740a725564623065cc08d9aaf928f1947409cdf30d120065cc03483f8c08e194740a88dea7420065cc07afb73d190194740f1a1444b1e065cc09357e718901947407923f3c81f065cc0978fa4a48719474050c422861d065cc0df6fb4e3861947406eddcd531d065cc0eae923f0871947406ef7729f1c065cc0fc54151a88194740f209d9791b065cc0c30fcea78e1947400a80f10c1a065cc08ecef9298e194740c3d32b6519065cc0eae923f0871947406519e25817065cc07f33315d881947402444f98216065cc082548a1d8d1947400d1cd0d215065cc0d0f1d1e28c1947403c6c223317065cc04b5af10d851947402592e86514065cc081cf0f2384194740cc7a319413065cc04a26a776861947408736001b10065cc0fdbca948851947401c9ab2d30f065cc0afeb17ec86194740da907f6610065cc091d26c1e871947404b04aa7f10065cc0eb1d6e8786194740e5f0492712065cc0c156091687194740d942908312065cc066a3737e8a194740d828eb3713065cc024b4e55c8a1947405664744012065cc0e0f42ede8f194740
  bbox:
  - -112.095903
  - 46.199345
  - -112.094716
  - 46.199904
  index_anchor_offset_m: 10.56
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
