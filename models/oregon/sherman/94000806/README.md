---
nrhp_ref: '94000806'
nrhp_refs_all:
- '94000806'
name: Moore, John and Helen, House
state: oregon
county: Sherman
county_slug: sherman
city: Moro
address: 66432 US 97
gers_id: 85db6e82-83d9-4c49-b79f-17bc213d0bfa
status: finished
publishable: true
held_reason: null
lon: -120.75453594285715
lat: 45.4456492
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000806
  review: pipeline/manual-review/94000806-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94000806.py
model_file: models/oregon/sherman/models-by-gers/85db6e82-83d9-4c49-b79f-17bc213d0bfa.gltf
index: models/oregon/sherman/index.yaml
anchor:
  lon: -120.75453594285715
  lat: 45.4456492
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000cf68ab9248305ec09a513de30cb94640922ae5104c305ec05990c1e50cb9464026eabb114c305ec001c7f9f609b94640cebbfb2d4b305ec001c7f9f609b94640cebbfb2d4b305ec0e399e15009b946402e88ed9348305ec04fda0a5009b94640cf68ab9248305ec09a513de30cb94640
  bbox:
  - -120.7546429
  - 45.4455967
  - -120.7544295
  - 45.4457061
  index_anchor_offset_m: 1.33
---

# 94000806 — Moore, John and Helen, House

66432 US 97, Moro, Sherman County, Oregon.

Status **finished**. GERS `85db6e82-83d9-4c49-b79f-17bc213d0bfa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000806.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
