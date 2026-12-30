---
nrhp_ref: 05001059
nrhp_refs_all:
- 05001059
name: Jeffrey, Oliver and Margaret, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3033 NE Bryce St.
gers_id: 972ef89a-1604-4d57-9fbd-9a84edb13223
status: finished
publishable: true
held_reason: null
lon: -122.63430779333333
lat: 45.55156697333334
eave_height_m: 6.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001059
  review: pipeline/manual-review/05001059-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05001059.py
model_file: models/oregon/multnomah/models-by-gers/972ef89a-1604-4d57-9fbd-9a84edb13223.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63430779333333
  lat: 45.55156697333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000b75384e599a85ec0c3e4fc039bc64640b7f1272a9ba85ec0457b61d79bc64640fecbfff59ba85ec034304d6c99c64640701d88d198a85ec06b35da6097c646403b4fe1ad98a85ec06bbf10cd97c64640ad24688297a85ec08920730a97c64640d619df1797a85ec0f4fe3f4e98c646402ab9799997a85ec017d522a298c646408993a06497a85ec023c55b4299c64640b3d0ce6996a85ec059969e9f98c646408adef30d96a85ec0c94b48b599c64640b8fd971098a85ec057a4d3049bc646404d4a41b797a85ec0215dc7139cc64640be89213999a85ec0f71f990e9dc64640b75384e599a85ec0c3e4fc039bc64640
  bbox:
  - -122.6345191
  - 45.5514844
  - -122.6341586
  - 45.551668
  index_anchor_offset_m: 4.57
---

# 05001059 — Jeffrey, Oliver and Margaret, House

3033 NE Bryce St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `972ef89a-1604-4d57-9fbd-9a84edb13223`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001059.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
