---
nrhp_ref: '94000887'
nrhp_refs_all:
- '94000887'
name: Gibson--Lebert House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 461 E. California St.
gers_id: 223e1a86-718f-4444-b60e-adbf084c0cd5
status: finished
publishable: true
held_reason: null
lon: -114.31035242857142
lat: 48.206348428571424
eave_height_m: 5.45
total_height_m: 8.16
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000887
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 15x18m rotated hexagon is deeper than house+porches (~12.6x13.7m modeled);
    placed on south portion, north excess likely rear porch/yard ML overreach.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000887.py
model_file: models/montana/flathead/models-by-gers/223e1a86-718f-4444-b60e-adbf084c0cd5.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31035242857142
  lat: 48.206348428571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000048a30227db935cc0a164726a671a4840079acfb9db935cc0a585cb2a6c1a484023658ba4dd935cc0103cbebd6b1a48409baf928fdd935cc0299831056b1a4840643a747ade935cc046b1dcd26a1a48402ff99ffcdd935cc02b3410cb661a484048a30227db935cc0a164726a671a4840
  bbox:
  - -114.310454
  - 48.206262
  - -114.310251
  - 48.206426
  index_anchor_offset_m: 1.71
---

# 94000887 — Gibson--Lebert House

461 E. California St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `223e1a86-718f-4444-b60e-adbf084c0cd5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000887.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story frame dwelling has a gabled roof covered with composition shingles
- wide eaves, exposed rafter tails, decorative knee braces under the eaves
- large gable-roofed dormer with a band of four 12-over-l windows and a low shingled balcony
- front porch is supported by large square columns
- Groups of three windows project in small square bays on the east and west elevations
- brick chimney is partially exposed on the west elevation and flares at the bottom

## Footprint mismatch

Footprint 15x18m rotated hexagon is deeper than house+porches (~12.6x13.7m modeled); placed on south portion, north excess likely rear porch/yard ML overreach.

## Gaps

- Overture eave 5.45/total 9.6 rejected for 1-story house; photo-proportion heights used
- Rear screened porch extent inferred from photo p.3
- Colors from B&W photos: light clapboard/dark shingle assumed

## Judge / review summary

_No judge/review summary recorded in index.yaml._
