---
nrhp_ref: '80003355'
nrhp_refs_all:
- '80003355'
name: Zorn, Casper, Farmhouse
state: oregon
county: Marion
county_slug: marion
city: St. Paul
address: NE of St. Paul at 8448 Champoeg Rd., NE
gers_id: b51f63ef-7a90-4e4d-8863-1337004e7c18
status: finished
publishable: true
held_reason: null
lon: -122.88624663076924
lat: 45.24548341538461
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003355
  review: pipeline/manual-review/80003355-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003355.py
model_file: models/oregon/marion/models-by-gers/b51f63ef-7a90-4e4d-8863-1337004e7c18.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.88624663076924
  lat: 45.24548341538461
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000a8e15b58b7b85ec0df4f8d976e9f464090824cd7b8b85ec0801942846e9f46402a4712ceb8b85ec04b96ee096d9f464094089e8cbbb85ec0e027b3e66c9f4640e8d8e66bbbb85ec0efe714e4679f4640066e9340b9b85ec0b3599a00689f46408907944db9b85ec06a172e066a9f46402b1f381db7b85ec02f89b3226a9f4640fc9a9b25b7b85ec0aba45f6c6b9f464044f174f8b5b85ec0221d797b6b9f464026aab706b6b85ec021fd9bbc6d9f464096a47c52b7b85ec08005d5ab6d9f4640a8e15b58b7b85ec0df4f8d976e9f4640
  bbox:
  - -122.8864471
  - 45.245358
  - -122.8861066
  - 45.2455625
  index_anchor_offset_m: 6.49
---

# 80003355 — Zorn, Casper, Farmhouse

NE of St. Paul at 8448 Champoeg Rd., NE, St. Paul, Marion County, Oregon.

Status **finished**. GERS `b51f63ef-7a90-4e4d-8863-1337004e7c18`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003355.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
