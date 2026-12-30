---
nrhp_ref: '79001424'
nrhp_refs_all:
- '79001424'
name: Ravalli County Courthouse
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 225 Bedford St.
gers_id: 1633a050-83ed-49e5-a0b9-ef91f07589af
status: finished
publishable: true
held_reason: null
lon: -114.15777695555556
lat: 46.24443342222222
eave_height_m: 6.5
total_height_m: 20.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001424.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001424.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001424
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
source_script: pipeline/manual/79001424.py
model_file: models/montana/ravalli/models-by-gers/1633a050-83ed-49e5-a0b9-ef91f07589af.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.15777695555556
  lat: 46.24443342222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000170335c6188a5cc06d65d35b4d1f4740b6300bed1c8a5cc01aaf2fc84c1f474021d0f46d1c8a5cc012d7d6f4451f474071653f41188a5cc0fa4c5189461f47401762f547188a5cc0acdd1be8461f47401e28017b168a5cc0dcbddc27471f47403ccbe2b4168a5cc0572f75464a1f474011a22188188a5cc0fecf06054a1f4740170335c6188a5cc06d65d35b4d1f4740
  bbox:
  - -114.1580155
  - 46.2443224
  - -114.1576221
  - 46.2445483
  index_anchor_offset_m: 4.37
---

# 79001424 — Ravalli County Courthouse

225 Bedford St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `1633a050-83ed-49e5-a0b9-ef91f07589af`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001424.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- nearly square mass, 62 ft x 72 ft; centrally located front entry (to the north) that projects out
- Four stepped-out brick pavillions mark the corners and are all capped by twin pediments except for the northwest pavillion which sponsors a single tower
- generally unbroken hip roof
- uncoursed stone rubble basement that rises a few feet above grade
- two story elevation above is built of well-fired dark reddish brown brick laid in common bond
- Single alligned windows establish each floor level in the pavillions, while four windows penetrate the wall surface on each floor of the central block

## Gaps

- Footprint-vs-text flagged: main block 19.7x23.1m vs text 18.9x21.9m; east wing in footprint (1974 structure) modeled as low wing, not visible in NW photo view; low wing at photo left/rear not separately in footprint.
- Height flagged: Overture 6.5m cannot be eave for basement + two tall stories; heights inferred from photo proportions, tower/dome/cupola approximate.
- Entry porch modeled central-north per text (photo compresses north facade, porch appears under tower); pediment lancets, blind stair arches and glass block simplified; no photo textures.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
