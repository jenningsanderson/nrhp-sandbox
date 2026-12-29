---
nrhp_ref: '90001587'
nrhp_refs_all:
- '90001587'
name: Hugo Community Baptist Church
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 6501 Hugo Rd.
gers_id: 33e00452-a0e2-4cb6-8a62-04bb8241d60f
status: held
publishable: false
held_reason: 'Footprint oversize/merged ML blob: 328m2 vs documented 39x45ft (~110m2) T-plan church; model
  at documented scale, needs rematch'
lon: -123.4019082
lat: 42.5846748
eave_height_m: 3.4
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001587
  review: pipeline/manual-review/90001587-REVIEW.md
quality:
  verdict: held
  held_reason: 'Footprint oversize/merged ML blob: 328m2 vs documented 39x45ft (~110m2) T-plan church;
    model at documented scale, needs rematch'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: area 328m2 vs ~110m2 documented; dims 27.0x18.6m vs 13.7x11.9m overall
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001587.py
model_file: models/oregon/josephine/models-by-gers/33e00452-a0e2-4cb6-8a62-04bb8241d60f.gltf
index: models/oregon/josephine/index.yaml
---

# 90001587 — Hugo Community Baptist Church

6501 Hugo Rd., Grants Pass, Josephine County, Oregon.

Status **held** — held: Footprint oversize/merged ML blob: 328m2 vs documented 39x45ft (~110m2) T-plan church; model at documented scale, needs rematch. GERS `33e00452-a0e2-4cb6-8a62-04bb8241d60f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001587.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

area 328m2 vs ~110m2 documented; dims 27.0x18.6m vs 13.7x11.9m overall

## Gaps

- HELD: ML footprint 328m2/27.0x18.6m vs documented 39x45ft T-plan ~110m2; model at documented scale inside polygon, rematch required
- Parsonage/teacherage (2nd contributing building) outside matched footprint, omitted and labelled; rafter tails/verge boards simplified

## Judge / review summary

independentReview: recorded (separate agent)
