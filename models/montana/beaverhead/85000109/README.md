---
nrhp_ref: '85000109'
nrhp_refs_all:
- '85000109'
name: Barrett Hospital
state: montana
county: Beaverhead
county_slug: beaverhead
city: Dillon
address: Chapman and S. Atlantic Sts.
gers_id: e928db54-f450-40e1-b67a-79401530f840
status: finished
publishable: true
held_reason: null
lon: -112.64234323199997
lat: 45.207604194000055
eave_height_m: null
total_height_m: 6.662670612335205
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000109
  review: pipeline/manual-review/85000109-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: L-shaped Overture footprint (42.3x25.4m, SW notch) followed as-is; text calls building
    rectangular - notch may merge/exclude ancillary massing, flagged.
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000109.py
model_file: models/montana/beaverhead/models-by-gers/e928db54-f450-40e1-b67a-79401530f840.gltf
index: models/montana/beaverhead/index.yaml
---

# 85000109 — Barrett Hospital

Chapman and S. Atlantic Sts., Dillon, Beaverhead County, Montana.

Status **finished**. GERS `e928db54-f450-40e1-b67a-79401530f840`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000109.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

L-shaped Overture footprint (42.3x25.4m, SW notch) followed as-is; text calls building rectangular - notch may merge/exclude ancillary massing, flagged.

## Gaps

- Overture heightM 6.66 rejected for basement+2 floors+attic; eave/ridge by photo proportion
- Brick colour inferred (nomination photos B&W)
- Fire escape simplified to landings/posts; dormer count 3+3 per text 'six dormer windows'
- Solarium glass-brick band simplified; interior not modelled

## Judge / review summary

independentReview: recorded (separate agent)
