---
nrhp_ref: '88001524'
nrhp_refs_all:
- '88001524'
name: Valley Hospital
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 405 Pine St.
gers_id: 757ca535-1eab-4e03-a41d-ad25665554a2
status: held
publishable: false
held_reason: Footprint 1352m2 exceeds 120x102ft (1137m2) nominated parcel and merges adjacent Valley Convalescent
  Hotel explicitly excluded in Sec7, needs rematch
lon: -121.7849154
lat: 42.2242765
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001524
  review: pipeline/manual-review/88001524-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint 1352m2 exceeds 120x102ft (1137m2) nominated parcel and merges adjacent Valley
    Convalescent Hotel explicitly excluded in Sec7, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/88001524.py
model_file: models/oregon/klamath/models-by-gers/757ca535-1eab-4e03-a41d-ad25665554a2.gltf
index: models/oregon/klamath/index.yaml
---

# 88001524 — Valley Hospital

405 Pine St., Klamath Falls, Klamath County, Oregon.

Status **held** — held: Footprint 1352m2 exceeds 120x102ft (1137m2) nominated parcel and merges adjacent Valley Convalescent Hotel explicitly excluded in Sec7, needs rematch. GERS `757ca535-1eab-4e03-a41d-ad25665554a2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001524.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)
