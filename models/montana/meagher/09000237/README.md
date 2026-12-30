---
nrhp_ref: 09000237
nrhp_refs_all:
- 09000237
name: Parberry Block East
state: montana
county: Meagher
county_slug: meagher
city: White Sulphur Springs
address: 18-20 E. Main St.
gers_id: 0cc567af-9735-4808-b13a-a326fde4b0eb
status: finished
publishable: true
held_reason: null
lon: -110.90282102
lat: 46.54800224
eave_height_m: 5.0
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000237
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture footprint 13.28x25.04m vs nomination approx 40x80ft (12.19x24.38m),
    close; model rooted to footprint. North facade is street frontage per text (not longest edge).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/09000237.py
model_file: models/montana/meagher/models-by-gers/0cc567af-9735-4808-b13a-a326fde4b0eb.gltf
index: models/montana/meagher/index.yaml
anchor:
  lon: -110.90282102
  lat: 46.54800224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000069c4aabc6b95bc0695721e52746474016719582c9b95bc00f54d7eb27464740b14c648bc9b95bc03748d27f204647406bd784b4c6b95bc0250bf37920464740069c4aabc6b95bc0695721e527464740
  bbox:
  - -110.9029263
  - 46.5478661
  - -110.9027508
  - 46.5480933
  index_anchor_offset_m: 2.83
---

# 09000237 — Parberry Block East

18-20 E. Main St., White Sulphur Springs, Meagher County, Montana.

Status **finished**. GERS `0cc567af-9735-4808-b13a-a326fde4b0eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000237.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, rectangular, brick building, approximately 40 ft. by 80 ft.
- constructed from brick and covered by a half-gable roof
- four brick pilasters, capped at each story with decorative brick coursing and rough-faced sandstone blocks
- central, narrow, slightly protruding bay at the center of the north elevation features a pressed-iron pediment
- second story features six one-over-one, wood-framed, original, double-hung windows: three across the east bay, one at the center, and two more spaced across the west bay
- Round arches, formed by two soldiered courses of brick, define the individual window openings

## Footprint mismatch

Minor: Overture footprint 13.28x25.04m vs nomination approx 40x80ft (12.19x24.38m), close; model rooted to footprint. North facade is street frontage per text (not longest edge).

## Gaps

- Photos PDF is NPS not-digitized placeholder (1 page viewed); sculpted from Section 7 + continuation text only, no photo comparison possible.
- Height not stated: parapet 8.5m / pediment 9.35m estimated from two described floors (manifest area-default rejected).
- Pilaster/bay widths and window spacing inferred; east upper window count 3 vs west 2 per text makes facade asymmetric as described.
- Faded painted advertisements on east wall omitted as geometry (no lettering fabricated); carved arch panels, rosettes and crosses simplified; canted east storefront panes not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
