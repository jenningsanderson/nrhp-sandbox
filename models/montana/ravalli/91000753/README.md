---
nrhp_ref: '91000753'
nrhp_refs_all:
- '91000753'
name: May, Charles, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 109 Church St.
gers_id: 292b763e-3326-46ca-9afa-8bf7d899aed8
status: finished
publishable: true
held_reason: null
lon: -114.09192638571429
lat: 46.51191291428571
eave_height_m: 5.21
total_height_m: 7.59
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000753
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint polygon fits overall extent; upright (north) / wing (south) /
    1927 west addition split inside polygon is interpretation of text+Photo p.1, not surveyed.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000753.py
model_file: models/montana/ravalli/models-by-gers/292b763e-3326-46ca-9afa-8bf7d899aed8.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09192638571429
  lat: 46.51191291428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000998c1997e0855cc08be1ea008841474056bf2db3e3855cc0d8c0b1c288414740a342d02ce4855cc04b5af10d854147404b00a370e2855cc04bd0baa184414740b629c35de2855cc09e865e35854147405139dcfde0855cc05131cedf84414740998c1997e0855cc08be1ea0088414740
  bbox:
  - -114.0920517
  - 46.5118601
  - -114.0918329
  - 46.5119861
  index_anchor_offset_m: 1.43
---

# 91000753 — May, Charles, House

109 Church St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `292b763e-3326-46ca-9afa-8bf7d899aed8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000753.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1%-story, wood framed vernacular house
- laid out in an L-shaped plan, with a main gabled upright and a side wing projecting to the south
- facade faces east toward Church Street
- open porch with a hipped roof spans the length of the wing
- Two turned columns support the porch roof with simple stick balustrade
- front (east) facing gable contains two windows

## Footprint mismatch

Minor: footprint polygon fits overall extent; upright (north) / wing (south) / 1927 west addition split inside polygon is interpretation of text+Photo p.1, not surveyed.

## Gaps

- South enclosed porch and screened rear porch simplified
- Upright/wing/addition split inside footprint is interpretation
- Colors inferred from B/W photo (light clapboard, dark shingles)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
