---
nrhp_ref: '12000085'
nrhp_refs_all:
- '12000085'
name: O.K. Theatre
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 208 W. Main St.
gers_id: 6e831b01-8a09-4478-b572-f4ab0f738e59
status: held
publishable: false
held_reason: 'Merged/oversize footprint: 75.7m-wide block row vs 60ft (18.3m) theatre; needs footprint
  split before publishing'
lon: -117.2795162
lat: 45.4252522
eave_height_m: 7.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000085
  review: pipeline/manual-review/12000085-REVIEW.md
quality:
  verdict: held
  held_reason: 'Merged/oversize footprint: 75.7m-wide block row vs 60ft (18.3m) theatre; needs footprint
    split before publishing'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint 75.7x34.9m vs text 60x110ft (18.3x33.5m)
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000085.py
model_file: models/oregon/wallowa/models-by-gers/6e831b01-8a09-4478-b572-f4ab0f738e59.gltf
index: models/oregon/wallowa/index.yaml
---

# 12000085 — O.K. Theatre

208 W. Main St., Enterprise, Wallowa County, Oregon.

Status **held** — held: Merged/oversize footprint: 75.7m-wide block row vs 60ft (18.3m) theatre; needs footprint split before publishing. GERS `6e831b01-8a09-4478-b572-f4ab0f738e59`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000085.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 75.7x34.9m vs text 60x110ft (18.3x33.5m)

## Gaps

- HELD: Overture footprint 75.7x34.9m is merged block row (2668m2) vs building 18.3x33.5m; theatre sub-volume centred on NRHP point, neighbours not modelled
- Nomination Photos PDF not digitized (.bad); photo evidence from Text-PDF embedded photos, labelled substitute

## Judge / review summary

Review verdicts: Verdict: **HELD** — held preserved, needs footprint split. independentReview: recorded (separate agent)
