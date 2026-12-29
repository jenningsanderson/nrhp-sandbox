---
nrhp_ref: '81000510'
nrhp_refs_all:
- '81000510'
name: Old Garfield School
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 528 Cottage St., NE
gers_id: a72404b3-5093-4a97-bec0-58fe8e551444
status: finished
publishable: true
held_reason: null
lon: -123.0309371
lat: 44.9434287
eave_height_m: 10.7
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000510
  review: pipeline/manual-review/81000510-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000510.py
model_file: models/oregon/marion/models-by-gers/a72404b3-5093-4a97-bec0-58fe8e551444.gltf
index: models/oregon/marion/index.yaml
---

# 81000510 — Old Garfield School

528 Cottage St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `a72404b3-5093-4a97-bec0-58fe8e551444`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000510.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint is plain rectangle: H-plan notches/longitudinal twin hip volumes not captured, single hip + dormers approximate; blind easterly side bays not distinguished
- Overture heightM 12.13 between eave 10.7 and ridge 14.1 (lidar mid-roof); ridge estimated

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)
