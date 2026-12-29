---
nrhp_ref: 05000932
nrhp_refs_all:
- 05000932
name: Hotel North Bend
state: oregon
county: Coos
county_slug: coos
city: North Bend
address: 768 Virginia St.
gers_id: 178b1272-38df-475a-9e48-296bb0d4a56b
status: held
publishable: false
held_reason: 'Footprint merged/oversize: 2991m2 block polygon vs documented 60x105ft (~585m2) hotel; model
  sculpted at documented scale at SE corner, needs rematch'
lon: -124.2245766
lat: 43.4070895
eave_height_m: 16.9
total_height_m: 18.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000932.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000932.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000932
  review: pipeline/manual-review/05000932-REVIEW.md
quality:
  verdict: held
  held_reason: 'Footprint merged/oversize: 2991m2 block polygon vs documented 60x105ft (~585m2) hotel;
    model sculpted at documented scale at SE corner, needs rematch'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: area 2991m2 vs documented ~585m2; dims 61.6x72.5m vs 32.0x18.3m
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000932.py
model_file: models/oregon/coos/models-by-gers/178b1272-38df-475a-9e48-296bb0d4a56b.gltf
index: models/oregon/coos/index.yaml
---

# 05000932 — Hotel North Bend

768 Virginia St., North Bend, Coos County, Oregon.

Status **held** — held: Footprint merged/oversize: 2991m2 block polygon vs documented 60x105ft (~585m2) hotel; model sculpted at documented scale at SE corner, needs rematch. GERS `178b1272-38df-475a-9e48-296bb0d4a56b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000932.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

area 2991m2 vs documented ~585m2; dims 61.6x72.5m vs 32.0x18.3m

## Gaps

- HELD: queue footprint 2991m2/61.6x72.5m merges whole block vs documented ~585m2/18.3x32.0m; model at documented scale at footprint SE corner, rematch required before publishing
- Mezzanine hidden from exterior not modeled; vinyl replacement windows shown as original triple sash; sign/lattice recess infill simplified

## Judge / review summary

independentReview: recorded (separate agent)
