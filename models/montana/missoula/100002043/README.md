---
nrhp_ref: '100002043'
nrhp_refs_all:
- '100002043'
name: West Fork Butte Lookout
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: West Fork Butte, Lolo National Forest.
gers_id: 799f906d-34c9-4b81-88a6-b41810d67adc
status: finished
publishable: true
held_reason: null
lon: -114.4158097
lat: 46.735750540000005
eave_height_m: 3.0
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002043
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Overture footprint 5.17x5.05m oversizes the nomination's stated 14x14 ft (4.27x4.27m)
    lookout by ~0.8m (likely eaves); evidence dimension modeled centered on footprint.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002043.py
model_file: models/montana/missoula/models-by-gers/799f906d-34c9-4b81-88a6-b41810d67adc.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.4158097
  lat: 46.735750540000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000bc4f9f2e9c9a5cc0efcc5f7c2c5e47407b8e23319c9a5cc04ecf60f82d5e4740d301ff4a9d9a5cc066112ff42d5e47404a630f489d9a5cc09cce04792c5e4740bc4f9f2e9c9a5cc0efcc5f7c2c5e4740
  bbox:
  - -114.4158504
  - 46.7357322
  - -114.4157826
  - 46.7357779
  index_anchor_offset_m: 0.72
---

# 100002043 — West Fork Butte Lookout

West Fork Butte, Lolo National Forest., Missoula, Missoula County, Montana.

Status **finished**. GERS `799f906d-34c9-4b81-88a6-b41810d67adc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002043.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 14 ft. by 14 ft. wood frame building with a pyramidal roof
- constructed on a mortared stone foundation
- Simple drop wood siding covers the lower portion
- entry into the lookout house is located at the west end of the north wall
- ribbon of four, nine-light windows are located above the wall east of the entry
- remaining three walls each contain a ribbon of five, nine-light window sashes

## Footprint mismatch

Overture footprint 5.17x5.05m oversizes the nomination's stated 14x14 ft (4.27x4.27m) lookout by ~0.8m (likely eaves); evidence dimension modeled centered on footprint.

## Gaps

- TEXT-ONLY: NPS Photos fetch returned 'Unknown Asset' PNG, no nomination photo viewed; render-vs-text review only
- Heights and siding color estimated (no photo/dimensions beyond 14x14 ft plan)
- Which 3 of 5 east shutters are closed is unsourced; middle three modeled
- Separate contributing shed, pit toilet and telephone poles not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
