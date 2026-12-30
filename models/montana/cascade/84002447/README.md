---
nrhp_ref: '84002447'
nrhp_refs_all:
- '84002447'
name: Margaret Block
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 413-415 Central Ave.
gers_id: 0e0cb1a1-1002-45d1-8069-2ec58293b7b2
status: finished
publishable: true
held_reason: null
lon: -111.29992258
lat: 47.50562324
eave_height_m: 5.0
total_height_m: 12.37
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002447
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'Minor: Overture rectangle 16.1x38.2m used as-is as party-wall block; depth unverified
    against nomination (no dimensions given).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/84002447.py
model_file: models/montana/cascade/models-by-gers/0e0cb1a1-1002-45d1-8069-2ec58293b7b2.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.29992258
  lat: 47.50562324
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ff28458630d35bc0110d41c4bcc047407a0d0bff33d35bc0b709f7cabcc047409e87c90a34d35bc0d5eb1681b1c0474023a3039230d35bc0c3ae377bb1c04740ff28458630d35bc0110d41c4bcc04740
  bbox:
  - -111.3000514
  - 47.5054163
  - -111.2998367
  - 47.5057615
  index_anchor_offset_m: 4.13
---

# 84002447 — Margaret Block

413-415 Central Ave., Great Falls, Cascade County, Montana.

Status **finished**. GERS `0e0cb1a1-1002-45d1-8069-2ec58293b7b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002447.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three story, masonry Margaret Block
- stone belt course, wide window openings with flat arches above and stone sills with decorative brick corbelling beneath
- corbelled parapet with stone coping, and pendant-like decorative brick work with horizontal bands
- central, sidewalk entry with oak double doors
- small gable roofed structure provided storage room for the residents' trunks
- present flat, sheet metal awning that spans the front facade

## Footprint mismatch

Minor: Overture rectangle 16.1x38.2m used as-is as party-wall block; depth unverified against nomination (no dimensions given).

## Gaps

- Height: Overture has no height (manifest 5.0m area-default rejected for 3 stories); parapet 11.6m/raised blocks 12.37m by photo p.3 proportion, not surveyed.
- Brick colour buff-brown inferred from B&W photos; no colour source in nomination.
- Party-wall side/rear window placement inferred (no exterior side/rear photos; pp.5,7 interior, p.9 historic streetscape).
- Sign/name-band lettering represented as stone band only, no text geometry.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
