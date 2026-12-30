---
nrhp_ref: '97001452'
nrhp_refs_all:
- '97001452'
name: Saco Mercantile
state: montana
county: Phillips
county_slug: phillips
city: Saco
address: 201 Taylor St.
gers_id: 91301958-9d1f-403b-b4bf-6b04e171213c
status: finished
publishable: true
held_reason: null
lon: -107.3434317818182
lat: 48.45667160909091
eave_height_m: 5.0
total_height_m: 9.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001452
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97001452.py
model_file: models/montana/phillips/models-by-gers/91301958-9d1f-403b-b4bf-6b04e171213c.gltf
index: models/montana/phillips/index.yaml
anchor:
  lon: -107.3434317818182
  lat: 48.45667160909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b00000074e72e2efad55ac058f1fc58773a4840b5d084dcfbd55ac06fff80bd783a484078369a12ffd55ac0fbe6feea713a4840374d4464fdd55ac0e4d87a86703a48400f924fd9fad55ac009a128756e3a4840e5fb98c5fad55ac01b0c1a9f6e3a484010148953f7d55ac0f91c0e01763a48405d7d8681f8d55ac07ce184f8763a484039735996f9d55ac02f08f6a9743a4840a3682fecfad55ac0b2fa7ec5753a484074e72e2efad55ac058f1fc58773a4840
  bbox:
  - -107.3436934
  - 48.4564959
  - -107.3432206
  - 48.4568097
  index_anchor_offset_m: 4.51
---

# 97001452 — Saco Mercantile

201 Taylor St., Saco, Phillips County, Montana.

Status **finished**. GERS `91301958-9d1f-403b-b4bf-6b04e171213c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97001452.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story brick building designed in the Western Commercial style
- central entrance flanked by display windows
- Engaged pilasters enframe the storefront
- third pilaster divides the upper story into two equal parts, each part houses two double-hung windows
- ornate metal and brick cornice crowns the front
- parapet walls step down toward the rear

## Gaps

- FOOTPRINT MISMATCH MAJOR: Overture/OSM merges western neighbour and notches NW quadrant; full 13.72x30.02m rectangle sculpted per text/photos, west-neighbour area left empty.
- Boarded upper front windows + corrugated mid-facade band + covered transom sculpted as photographed (alterations, reversible per text).
- Lee painted sign modeled as blank panel (no lettering texture). East lean-to neighbour not modeled. Parapet 8.7m photo ratio, no Overture height.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
