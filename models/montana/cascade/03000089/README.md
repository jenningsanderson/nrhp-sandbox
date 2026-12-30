---
nrhp_ref: 03000089
nrhp_refs_all:
- 03000089
name: Neihart School
state: montana
county: Cascade
county_slug: cascade
city: Neihart
address: 200 S. Main St.
gers_id: 11c7566b-c18d-4c4c-a9d0-7d7b9efff68e
status: finished
publishable: true
held_reason: null
lon: -110.73156544444446
lat: 46.929197333333335
eave_height_m: 5.22
total_height_m: 10.39
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000089
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: T footprint used as-is (rotated ~45 deg, 58x58 m bbox); entrance enclosures
    project beyond polygon edges as built. Classroom/gym widths make roof pitches shallower than photos
    suggest; ridges raised and flagged in gaps rather than narrowing footprint.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/03000089.py
model_file: models/montana/cascade/models-by-gers/11c7566b-c18d-4c4c-a9d0-7d7b9efff68e.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -110.73156544444446
  lat: 46.929197333333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000baf94674cfae5bc08a00a777f17647408484285fd0ae5bc03e97a949f0764740e6797077d6ae5bc0cea8f92af97647404af1f109d9ae5bc06a4b1de4f57647403b70ce88d2ae5bc063096b63ec764740b2a03028d3ae5bc00af2b391eb764740bf9cd9aed0ae5bc083bef4f6e776474032ace28dccae5bc08d9c853ded764740baf94674cfae5bc08a00a777f1764740
  bbox:
  - -110.731997
  - 46.928954
  - -110.731235
  - 46.929479
  index_anchor_offset_m: 6.5
---

# 03000089 — Neihart School

200 S. Main St., Neihart, Cascade County, Montana.

Status **finished**. GERS `11c7566b-c18d-4c4c-a9d0-7d7b9efff68e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000089.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- long, one-story, T-shaped school building
- constructed of darkstained logs, and includes a low, one-story, side-gabled classroom wing to the north and a high, front-gabled gymnasium to the south
- D-shaped logs fit snugly together, and no daub or chinking is present
- logs extend slightly beyond the plane of the building walls at the corners
- square, brick chimney protrudes from high in the west slope, off-center to the south
- east elevation features nine window openings across the north wing. Eight of these contain tripled, four-over four light windows

## Footprint mismatch

Minor: T footprint used as-is (rotated ~45 deg, 58x58 m bbox); entrance enclosures project beyond polygon edges as built. Classroom/gym widths make roof pitches shallower than photos suggest; ridges raised and flagged in gaps rather than narrowing footprint.

## Gaps

- Classroom wing 42x16 m and gym 26.6x17.6 m follow footprint; roof pitches in photos steeper than footprint widths imply, ridges raised by photo proportion (classroom ridge 7.0 m, gym ridge 9.8 m, chimney 10.39 m vs manifest total 10.02 m)
- Compass directions in text map to rotated local sides (east=+v NE side, north=+u NW end); building axis is ~45 deg to cardinal
- West classroom in-fill pattern simplified (2 glazed, 6 in-filled of 8 openings)
- Sign lettering not modeled (white sign boards only); storage sheds excluded as separate/non-primary
- Roof material split (composite east/north/south, corrugated metal west) not distinguished by color

## Judge / review summary

_No judge/review summary recorded in index.yaml._
