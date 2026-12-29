---
nrhp_ref: '95000661'
nrhp_refs_all:
- '95000661'
name: Socialist Hall
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 1957 Harrison Ave.
gers_id: fc841b41-bd2f-4ab4-83b1-7ca02f7342e4
status: finished
publishable: true
held_reason: null
lon: -112.513043
lat: 45.9937967
eave_height_m: 6.59
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000661
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95000661.py
model_file: models/montana/silver_bow/models-by-gers/fc841b41-bd2f-4ab4-83b1-7ca02f7342e4.gltf
index: models/montana/silver_bow/index.yaml
---

# 95000661 — Socialist Hall

1957 Harrison Ave., Butte, Silver Bow County, Montana.

Status **finished**. GERS `fc841b41-bd2f-4ab4-83b1-7ca02f7342e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000661.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story building with highly decorative dichromatic brickwork
- primary facade (east elevation) faces Harrison Avenue and is clad with chocolate colored and beige brick
- horizontal banding of four courses of beige brick with one recessed course of chocolate brick
- vertical area of chocolate brick with a quoin detailing
- four main window openings are large six-over-six double hung units
- beige segmental arches with chocolate brick eyebrows

## Gaps

- Height photo-ratio estimate; Overture 6.59m rejected as too low for storefront + high-ceiling hall + parapet.
- Pediment inscription/numerals/logo rendered as panel/disc/diamond blocks, no lettering; neon sign in text absent in 1994 photo (Fran Johnson sign band modeled blank).
- Side/rear walls use beige brick palette; text says common soft brick (redder) — single wall texture limit. Segmental arches approximated semicircular; anchor bolts/fractures not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
