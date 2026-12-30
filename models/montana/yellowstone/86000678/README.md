---
nrhp_ref: '86000678'
nrhp_refs_all:
- '86000678'
name: US Post Office and Courthouse--Billings
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 2602 First Ave. N
gers_id: 7c61744c-2ed2-4465-8547-5e20f9436a64
status: finished
publishable: true
held_reason: null
lon: -108.50339448666666
lat: 45.782889293333334
eave_height_m: 6.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000678
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000678.py
model_file: models/montana/yellowstone/models-by-gers/7c61744c-2ed2-4465-8547-5e20f9436a64.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50339448666666
  lat: 45.782889293333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000f000000b768b74c3c205bc0a83d80a037e446404c5304383d205bc0d8adafbf36e44640ee539ff53a205bc0fe39162532e44640b36c9c033a205bc075c69c0c33e44640f564fed137205bc0710168942ee446402dcf83bb33205bc0e04e7d7b32e446408748974833205bc0ab83729131e4464058f844e831205bc0ce9bd4e132e44640341fc65a32205bc06ea708cb33e446402ed5bb2e32205bc08012faf433e44640de9b95a336205bc0f30a9f083de44640c068458a37205bc00b39002c3ce44640f51fe39b37205bc00b6712503ce44640ed1f555e3c205bc0a86b92c437e44640b768b74c3c205bc0a83d80a037e44640
  bbox:
  - -108.5037365
  - 45.7826715
  - -108.5030461
  - 45.7831126
  index_anchor_offset_m: 1.29
---

# 86000678 — US Post Office and Courthouse--Billings

2602 First Ave. N, Billings, Yellowstone County, Montana.

Status **finished**. GERS `7c61744c-2ed2-4465-8547-5e20f9436a64`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000678.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three story structure on a raised basement with flat roof
- front facade is symmetrical and divided into seven bays—five in a slightly projecting central salient and one in each of the end wings
- Horizontally rusticated limestone delineates the first story
- A balustraded parapet resting atop a projecting cornice terminates the facade
- Round-arch window bays extending through the second and third stories
- Flat pilasters topped with flat, fluted capitals separate and frame the window bays

## Gaps

- Heights inferred (parapet 13.85m, penthouse 16.0m); no Overture height, placeholder area-default 6.5m rejected.
- Penthouse size/position from photos pp.1/3 only (not in text); exact plan inferred.
- Single wall texture: limestone front/east are trim overlays on buff-brick wall; west/rear brick vs limestone contrast is by overlay only.
- West/rear window rhythm inferred from text motif; no west/rear photos in PDF.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
