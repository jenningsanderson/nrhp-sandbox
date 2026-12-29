---
nrhp_ref: 00000448
nrhp_refs_all:
- 00000448
name: Fairmount Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1920 NW 26th Ave.
gers_id: 295179c5-f571-4b44-96bc-889dd258596e
status: finished
publishable: true
held_reason: null
lon: -122.7044144
lat: 45.5364582
eave_height_m: 6.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000448
  review: pipeline/manual-review/00000448-REVIEW.md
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
source_script: pipeline/manual/00000448.py
model_file: models/oregon/multnomah/models-by-gers/295179c5-f571-4b44-96bc-889dd258596e.gltf
index: models/oregon/multnomah/index.yaml
---

# 00000448 — Fairmount Hotel

1920 NW 26th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `295179c5-f571-4b44-96bc-889dd258596e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000448.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Courtyard elevations simplified; solarium porch enclosure not modelled (historic, removed)
- Foundation slope to north simplified

## Judge / review summary

independentReview: recorded (separate agent)
