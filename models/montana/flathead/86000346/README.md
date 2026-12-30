---
nrhp_ref: '86000346'
nrhp_refs_all:
- '86000346'
name: Huckleberry Fire Outlook
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Summit of Huckleberry Mt.
gers_id: a2b9762e-e73d-43e0-8e31-a273f5e84bb7
status: finished
publishable: true
held_reason: null
lon: -114.13449075999999
lat: 48.60042362
eave_height_m: 3.0
total_height_m: 6.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000346
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint 5.4x6.18m rectangle vs text 14x14ft (4.27m) square: footprint evidently
    includes catwalk/stair and is not square. Cab/lower sculpted 4.27m square centered, catwalk to 5.67m
    square; stair extends west beyond footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000346.py
model_file: models/montana/flathead/models-by-gers/a2b9762e-e73d-43e0-8e31-a273f5e84bb7.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.13449075999999
  lat: 48.60042362
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000b0e99cfa9b885cc036c24769db4c484051ca5af99b885cc0376c5b94d94c4840bd83e9c59a885cc061eb0896d94c48401ca32bc79a885cc06041f56adb4c4840b0e99cfa9b885cc036c24769db4c4840
  bbox:
  - -114.1345202
  - 48.60039
  - -114.1344466
  - 48.6004461
  index_anchor_offset_m: 0.82
---

# 86000346 — Huckleberry Fire Outlook

Summit of Huckleberry Mt., West Glacier, Flathead County, Montana.

Status **finished**. GERS `a2b9762e-e73d-43e0-8e31-a273f5e84bb7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000346.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, square (14x14 ft.), frame building with 1'xlO" lapboard siding
- pyramidal hip roof covered with rolled asphalt
- The lower level is solid with a single board-and-batten entry
- The upper level is reached by a 2x8" plank stairway
- Double pane windows and a catwalk wrap around four sides of the upper level
- 14xl4-ft. house set on a 10-ft. tower with catwalk

## Footprint mismatch

Footprint 5.4x6.18m rectangle vs text 14x14ft (4.27m) square: footprint evidently includes catwalk/stair and is not square. Cab/lower sculpted 4.27m square centered, catwalk to 5.67m square; stair extends west beyond footprint.

## Gaps

- Stair compass side not stated; placed along south face descending west to match photo p.1 left-side stair (orientation inferred).
- Lower-level small window positions inferred from single exterior photo.
- Cab door placed west (stair side inferred); interior photos pp.3,5 confirm glazing/door type only.
- Lightning rod + stove flue from photos; heights cab/roof by proportion above 10ft tower.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
