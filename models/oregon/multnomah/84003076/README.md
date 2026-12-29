---
nrhp_ref: '84003076'
nrhp_refs_all:
- '84003076'
name: Commodore Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1609 SW Morrison St.
gers_id: 656d7d90-a4a4-415d-bfe8-e06abb20c5a3
status: finished
publishable: true
held_reason: null
lon: -122.6884041
lat: 45.5218899
eave_height_m: 15.9
total_height_m: 16.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003076
  review: pipeline/manual-review/84003076-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003076.py
model_file: models/oregon/multnomah/models-by-gers/656d7d90-a4a4-415d-bfe8-e06abb20c5a3.gltf
index: models/oregon/multnomah/index.yaml
---

# 84003076 — Commodore Hotel

1609 SW Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `656d7d90-a4a4-415d-bfe8-e06abb20c5a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003076.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Sculpted birds/volutes approximated as accent blocks; ball caps as low prisms; neon canopy/signage not modelled
- Overture floors=5 vs text 4-story+base; modelled per text

## Judge / review summary

independentReview: recorded (separate agent)
