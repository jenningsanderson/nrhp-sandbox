---
nrhp_ref: '73001576'
nrhp_refs_all:
- '73001576'
name: Baldwin Hotel
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 31 Main St.
gers_id: 3111ae1d-ebe5-4253-83de-a12408000831
status: finished
publishable: true
held_reason: null
lon: -121.7884619
lat: 42.2203308
eave_height_m: 12.9
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001576
  review: pipeline/manual-review/73001576-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: PUBLISHABLE. Gaps: rear unseen; eave estimated. | Verdict:
    PUBLISHABLE. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/73001576.py
model_file: models/oregon/klamath/models-by-gers/3111ae1d-ebe5-4253-83de-a12408000831.gltf
index: models/oregon/klamath/index.yaml
---

# 73001576 — Baldwin Hotel

31 Main St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `3111ae1d-ebe5-4253-83de-a12408000831`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001576.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 3.12 rejected (4 stories in text/photo); eave 12.9m estimated 3.7+3x3.05
- Footprint 20.4x33.6m vs text ca.22x30.5m - close, footprint kept; rear elevation unseen, sparse windows inferred
- Independent review iteration3: facade corrected to text/photo 4-2-4 grouped bays; rear elevation unseen

## Judge / review summary

Review verdicts: Verdict: PUBLISHABLE. Gaps: rear unseen; eave estimated. | Verdict: PUBLISHABLE. independentReview: recorded (separate agent)
