---
nrhp_ref: '98000124'
nrhp_refs_all:
- '98000124'
name: Rialto Theater
state: montana
county: Powell
county_slug: powell
city: Dear Lodge
address: 418 Main St.
gers_id: 9bcf7af0-97d2-4ed4-8b2c-c232bfb545bc
status: finished
publishable: true
held_reason: null
lon: -112.73560864285714
lat: 46.398183485714284
eave_height_m: 6.5
total_height_m: 12.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000124
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: true
  footprint_mismatch: 'Minor-moderate: OSM footprint (named Rialto Cinema) 38.2m deep x 24.5m facade fits
    theater; SE step (south wall y-10, front block to y-14.1 for east 7m) modeled as wider lobby/front
    block — may include adjacent building fabric. West 1-story projection inset within footprint west
    edge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98000124.py
model_file: models/montana/powell/models-by-gers/9bcf7af0-97d2-4ed4-8b2c-c232bfb545bc.gltf
index: models/montana/powell/index.yaml
anchor:
  lon: -112.73560864285714
  lat: 46.398183485714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000700000080fdc68d112f5cc05928e329f532474086ebac71112f5cc008872870fc32474005acb074192f5cc06d1e87c1fc3247407c3bd395192f5cc0bd2fd39bf63247400e6d5bef122f5cc0a691e057f6324740564acff4122f5cc0ca9b0d43f532474080fdc68d112f5cc05928e329f5324740
  bbox:
  - -112.7359366
  - 46.3981068
  - -112.7354397
  - 46.3983385
  index_anchor_offset_m: 8.69
---

# 98000124 — Rialto Theater

418 Main St., Dear Lodge, Powell County, Montana.

Status **finished**. GERS `9bcf7af0-97d2-4ed4-8b2c-c232bfb545bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000124.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The Rialto is a two-story masonry building
- flat roof of the main portion of the building has a built-up surface; a mansard style roof along the front (east) elevation is covered with red clay tiles
- north third of the asymmetrical facade contains a projecting entrance pavilion
- flanked by pairs of fluted columns with Corinthian capitals
- pavilion terminates in a shaped roof parapet with a decorative terra cotta shield in the center
- remaining two-thirds of the facade contains five bays

## Footprint mismatch

Minor-moderate: OSM footprint (named Rialto Cinema) 38.2m deep x 24.5m facade fits theater; SE step (south wall y-10, front block to y-14.1 for east 7m) modeled as wider lobby/front block — may include adjacent building fabric. West 1-story projection inset within footprint west edge.

## Gaps

- Heights by photo proportion vs 24.5m facade (parapet 9.8/mansard 11.15/fly loft 12.0/vent 12.55); area-default 6.5m rejected
- SE front block wider than auditorium south wall may be lobby or merged neighbour; modeled as facade block
- Interior photos (rest of 30pp Photos PDF) not used; exterior pp.1-4 viewed
- Marquee lettering/blade sign graphics not modeled (no photo textures); chains approximated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
