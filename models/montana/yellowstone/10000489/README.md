---
nrhp_ref: '10000489'
nrhp_refs_all:
- '10000489'
name: Dude Rancher Lodge
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 415 N 29th St
gers_id: 8ad2cdb0-2b3f-4751-9b78-90671ede8c54
status: finished
publishable: true
held_reason: null
lon: -108.5094849
lat: 45.7848205
eave_height_m: 4.69
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000489
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'U-shaped footprint is structurally correct (courtyard notch present) but oversized:
    wings 17.1/12.0 m wide vs text 14.0/7.9 m, frontage 51.8 vs 45.4 m. Text wing widths sculpted inside
    footprint outer (W/N/S/E) edges; courtyard consequently wider than polygon notch.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/10000489.py
model_file: models/montana/yellowstone/models-by-gers/8ad2cdb0-2b3f-4751-9b78-90671ede8c54.gltf
index: models/montana/yellowstone/index.yaml
---

# 10000489 — Dude Rancher Lodge

415 N 29th St, Billings, Yellowstone County, Montana.

Status **finished**. GERS `8ad2cdb0-2b3f-4751-9b78-90671ede8c54`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000489.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, U-shaped Ranch-style motel that faces west onto North 29 Street
- 149 feet along North 29th Street with the arms of the U, which open to the east
- arms of the U are two-story and connected along the west by a one-story section with an 18-foot wide vehicular pass-through
- upper walls of the building are wood framed with cedar board and batten siding
- ground floor is clad in sand-molded orangey-red brick
- north wing is 137 feet in length and 46 feet wide, covered by a low-pitched gable roof

## Footprint mismatch

U-shaped footprint is structurally correct (courtyard notch present) but oversized: wings 17.1/12.0 m wide vs text 14.0/7.9 m, frontage 51.8 vs 45.4 m. Text wing widths sculpted inside footprint outer (W/N/S/E) edges; courtyard consequently wider than polygon notch.

## Gaps

- Photos PDF is NPS not-digitized placeholder (22151 bytes, viewed p.1) — sculpted from Section 7 text only, fenestration counts from text, no photo comparison
- Sign lettering (Dude Rancher Lodge plastic sign, low-clearance sign) represented as plain panels, no text geometry
- Brick courtyard alley wall + wrought-iron arch sign are site features, not modeled
- Cedar upper zone uses trim material (light tan) — only 4 glTF materials available; board-batten verticals modeled
- Heights estimated for 2-story motel (eave 6.1, ridge 7.6 m); Overture ML 4.69 m rejected as too low
- 2000 south vestibule extent from footprint protrusion + text, approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
