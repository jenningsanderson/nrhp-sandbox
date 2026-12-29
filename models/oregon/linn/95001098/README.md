---
nrhp_ref: '95001098'
nrhp_refs_all:
- '95001098'
name: Z.C.B.J. Tolstoj Lodge No. 224
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 37091 Richardson Gap Rd.
gers_id: dd3c7328-3e66-480c-a61c-067ddceb71b3
status: held
publishable: false
held_reason: Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls
  extrude carport strip to full 2st eave, needs rematch/split
lon: -122.8039692
lat: 44.6602434
eave_height_m: 7.3
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001098
  review: pipeline/manual-review/95001098-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls
    extrude carport strip to full 2st eave, needs rematch/split
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint merges lodge with east carport addition
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: HELD after
    independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/95001098.py
model_file: models/oregon/linn/models-by-gers/dd3c7328-3e66-480c-a61c-067ddceb71b3.gltf
index: models/oregon/linn/index.yaml
---

# 95001098 — Z.C.B.J. Tolstoj Lodge No. 224

37091 Richardson Gap Rd., Scio, Linn County, Oregon.

Status **held** — held: Footprint 454m2 = 84x38ft lodge (297m2) + 20ft east carport merged into one polygon; walls extrude carport strip to full 2st eave, needs rematch/split. GERS `dd3c7328-3e66-480c-a61c-067ddceb71b3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint merges lodge with east carport addition

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: HELD after independent review.
