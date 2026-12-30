---
nrhp_ref: '94000866'
nrhp_refs_all:
- '94000866'
name: Rainbow Conoco
state: montana
county: Toole
county_slug: toole
city: Shelby
address: 400 Main St.
gers_id: 5c2e25ea-6b7e-4549-8bb6-476175f4de04
status: finished
publishable: true
held_reason: null
lon: -111.85982127272727
lat: 48.50629372727272
eave_height_m: 4.17
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000866.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000866.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000866
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM polygon (16.3x23.1m bbox, 233m2) merges historic station with
    1975 metal addition and NE protrusions. Model is the 14.2x6.6m historic station on the SE rectangle
    of the polygon (front-axis u -9.6..4.6, v 1.6..8.2); the 12.0x10.6m NE block is left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000866.py
model_file: models/montana/toole/models-by-gers/5c2e25ea-6b7e-4549-8bb6-476175f4de04.gltf
index: models/montana/toole/index.yaml
anchor:
  lon: -111.85982127272727
  lat: 48.50629372727272
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b0000003e05c07806f75bc0f52b9d0fcf40484062f5471806f75bc060ae450bd0404840e485747808f75bc071e5ec9dd1404840d7bd158909f75bc0724d81ccce4048401f9e25c808f75bc03d0cad4ece40484096ce876709f75bc0bb61dba2cc404840af78ea9106f75bc057d0b4c4ca40484068cc24ea05f75bc07a724d81cc40484008aa46af06f75bc0afb321ffcc404840c1fd800706f75bc0a2d11dc4ce4048403e05c07806f75bc0f52b9d0fcf404840
  bbox:
  - -111.859957
  - 48.506188
  - -111.859736
  - 48.506397
  index_anchor_offset_m: 2.73
---

# 94000866 — Rainbow Conoco

400 Main St., Shelby, Toole County, Montana.

Status **finished**. GERS `5c2e25ea-6b7e-4549-8bb6-476175f4de04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000866.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- steeply pitched gable roof and perpendicular gabled service bays
- off-white glazed brick exterior contrasts nicely with the dark green asphalt shingle roof
- Orange-red natural brick trim surrounds the centrally positioned metal plate glass office door
- Two almost square, fixed single pane windows flank the front entry
- a twenty-nine by thirty-five foot, flat roof metal structure that adjoins the earlier 1941 service bay
- three smaller four pane windows and a wood door along the rear and southeast side of the office

## Footprint mismatch

MAJOR: Overture/OSM polygon (16.3x23.1m bbox, 233m2) merges historic station with 1975 metal addition and NE protrusions. Model is the 14.2x6.6m historic station on the SE rectangle of the polygon (front-axis u -9.6..4.6, v 1.6..8.2); the 12.0x10.6m NE block is left empty.

## Gaps

- 1975 flat-roof metal addition excluded as separate/non-historic mass; pumps, signage lettering and canopy not modeled (sign bands only, no lettering).
- Bay rear windows inferred; rear elevation only partly photographed (p.5).
- Heights by photo proportion; no NRHP dimension given.
- Iteration 1-2 scratch renders were cleaned from shared scratch by a concurrent batch before copying; iteration findings recorded below, final-iteration renders retained.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
