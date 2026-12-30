---
nrhp_ref: '83001077'
nrhp_refs_all:
- '83001077'
name: Fort Peck Theatre
state: montana
county: Valley
county_slug: valley
city: Fort Peck
address: Missouri Ave.
gers_id: cbb15199-a367-4aff-9e88-cdca7b77aed7
status: finished
publishable: true
held_reason: null
lon: -106.45057814444445
lat: 48.00753941111111
eave_height_m: 8.03
total_height_m: 14.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001077
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001077.py
model_file: models/montana/valley/models-by-gers/cbb15199-a367-4aff-9e88-cdca7b77aed7.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.45057814444445
  lat: 48.00753941111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000090000007777ae39d19c5ac0f7b1dd98f900484067bf492eda9c5ac0b9dd70c4ff0048407d5468c5dc9c5ac08cb96b09f90048400ef3e505d89c5ac0be1b66c3f5004840d9f39084d89c5ac0d6bf907af4004840bce6559dd59c5ac0313fdc7af2004840ab083719d59c5ac0fa53f4d1f3004840462f59cbd39c5ac0ad461becf20048407777ae39d19c5ac0f7b1dd98f9004840
  bbox:
  - -106.4509748
  - 48.0073999
  - -106.4502701
  - 48.0078054
  index_anchor_offset_m: 8.33
---

# 83001077 — Fort Peck Theatre

Missouri Ave., Fort Peck, Valley County, Montana.

Status **finished**. GERS `cbb15199-a367-4aff-9e88-cdca7b77aed7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001077.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single story wood frame Swiss Chalet style building, with arts and crafts ornamentation
- doors, sash, storm sash, screens and shutters were painted in blue, green, red, or maroon with the main exterior stained brown
- building measures 145 feet in length and 74 feet in width
- Centered on the principle facade is a steep-roofed, false dormer with a miniature balcony that overlooks an extended lower balcony
- Flanking stairways leading from the second level balcony to the ground
- Chevron-patterned painted wood siding, bracketed eaves, and jig-sawed verge boards and balusters complete the exterior decorative treatment

## Gaps

- Footprint 45.7x25.4m vs text 145x74ft (44.2x22.6m): main box built to text dims inside footprint, stairs/balcony account for extra width -- flagged mismatch, coordinator to note.
- Chevron siding is texture-scale; clapboard texture used, diagonal battens tried in render2 and removed as cross-hatch. Sign band unlettered (no text geometry).
- Side/rear fenestration sparse in photos; rear door/windows inference, shed door SW from p.1.
- Eave 7.9m (Overture ML 8.03m), peak/spire/weathervane photo ratio.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
