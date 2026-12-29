---
nrhp_ref: 08001222
nrhp_refs_all:
- 08001222
name: Greve's Tourist Cabins
state: montana
county: Flathead
county_slug: flathead
city: Lake McDonald
address: W. side of Going-to-the-Sun Rd., Glacier National Park
gers_id: ebca07e5-7d95-48ad-a725-593e5ea2d060
status: finished
publishable: true
held_reason: null
lon: -113.87175189299995
lat: 48.62355212400007
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001222
  review: pipeline/manual-review/08001222-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: 'Complex: footprint 15.6x7.1m single cabin; other 6 contributing not in footprint'
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/08001222.py
model_file: models/montana/flathead/models-by-gers/ebca07e5-7d95-48ad-a725-593e5ea2d060.gltf
index: models/montana/flathead/index.yaml
---

# 08001222 — Greve's Tourist Cabins

W. side of Going-to-the-Sun Rd., Glacier National Park, Lake McDonald, Flathead County, Montana.

Status **finished**. GERS `ebca07e5-7d95-48ad-a725-593e5ea2d060`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001222.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Complex: footprint 15.6x7.1m single cabin; other 6 contributing not in footprint

## Gaps

- Only matched main cabin modeled of 7 contributing buildings
- Screening as open porch; shake/asphalt roof split not shown

## Judge / review summary

independentReview: recorded (separate agent)
