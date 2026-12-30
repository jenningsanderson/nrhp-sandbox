---
nrhp_ref: '15000160'
nrhp_refs_all:
- '15000160'
name: Graf, Arnold, House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 633 Highland Park Dr.
gers_id: ed8c5e30-0f4e-4892-be61-8751d17c960e
status: finished
publishable: true
held_reason: null
lon: -108.53257479999999
lat: 45.797144
eave_height_m: 4.91
total_height_m: 7.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000160
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: OSM footprint is a plain 9.5x13.3m rectangle; model follows it for main walls but
    vestibule projects ~0.5m south of it, west chimney ~0.7m west, and SE terrace is recessed within the
    rectangle (column at corner) — terrace/vestibule/chimney projections are not in the footprint. Detached
    NE garage is a separate footprint and not modeled.
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/15000160.py
model_file: models/montana/yellowstone/models-by-gers/ed8c5e30-0f4e-4892-be61-8751d17c960e.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.53257479999999
  lat: 45.797144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000002444f98216225bc0015130630ae646402444f98216225bc056478e7406e646409605137f14225bc056478e7406e646409605137f14225bc0015130630ae646402444f98216225bc0015130630ae64640
  bbox:
  - -108.532624
  - 45.797072
  - -108.532501
  - 45.797192
  index_anchor_offset_m: 1.63
---

# 15000160 — Graf, Arnold, House

633 Highland Park Dr., Billings, Yellowstone County, Montana.

Status **finished**. GERS `ed8c5e30-0f4e-4892-be61-8751d17c960e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000160.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- steeply side-gabled building with an intersecting gable off the north end
- A steep gable-roofed entry vestibule exhibits an attenuated steep west roof slope similar to a cat-slide
- multi-colored face bricks arranged in the running bond pattern
- Decorative half-timbering fills the gable ends, displaying white timbers with pink-tinted rough textured stucco infilling
- All gable roofs have metal end finials
- Ornamental white marble stone ashlar quoins (or blocks) surround the door entrance, topped by a flat stepped arch with centered keystone

## Footprint mismatch

OSM footprint is a plain 9.5x13.3m rectangle; model follows it for main walls but vestibule projects ~0.5m south of it, west chimney ~0.7m west, and SE terrace is recessed within the rectangle (column at corner) — terrace/vestibule/chimney projections are not in the footprint. Detached NE garage is a separate footprint and not modeled.

## Gaps

- TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder; no photo comparison possible (side-by-side shows placeholder)
- Roof intersection geometry (south side-gable vs north intersecting gable) interpreted from text; exact valleys inferred
- Half-timber pattern simplified to strips; pink stucco approximated with trim material
- Curved glass-block terrace wall and curved rake returns simplified to flat panels
- Eave 3.3m/ridge 6.9m from one-story steep-roof text; Overture ML height 4.91m flagged; total 7.55m is chimney cap
- Detached garage, retaining walls, privacy wall not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
