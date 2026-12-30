---
nrhp_ref: '90000276'
nrhp_refs_all:
- '90000276'
name: DeHart, Edward J., House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 3820 Westcliff Dr.
gers_id: c85d2ba4-a59e-42fa-b495-81101dfdd612
status: finished
publishable: true
held_reason: null
lon: -121.5473268
lat: 45.712979000000004
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000276
  review: pipeline/manual-review/90000276-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000276.py
model_file: models/oregon/hood_river/models-by-gers/c85d2ba4-a59e-42fa-b495-81101dfdd612.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5473268
  lat: 45.712979000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d93f4f0306635ec05456d3f544db46404eee77280a635ec0e316f37343db46401f84807c09635ec08c67d0d03fdb4640aad5575705635ec02c2b4d4a41db4640d93f4f0306635ec05456d3f544db4640
  bbox:
  - -121.547495
  - 45.712885
  - -121.547201
  - 45.713042
  index_anchor_offset_m: 2.41
---

# 90000276 — DeHart, Edward J., House

3820 Westcliff Dr., Hood River, Hood River County, Oregon.

Status **finished**. GERS `c85d2ba4-a59e-42fa-b495-81101dfdd612`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000276.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
