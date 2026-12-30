---
nrhp_ref: '80002430'
nrhp_refs_all:
- '80002430'
name: Brooks Hotel
state: montana
county: Ravalli
county_slug: ravalli
city: Corvallis
address: Off East Side Hwy.
gers_id: 50974928-6cfd-46f8-9219-887d5f323802
status: finished
publishable: true
held_reason: null
lon: -114.11325916666667
lat: 46.31275967777778
eave_height_m: 5.33
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002430.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002430.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002430
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint 16.6x11.1m with SE notch used as outer bounds; main block inset
    W/N for tower+porch, east wing+screened porch fill NE protrusion, south hex bay flush with south edge;
    porch steps extend ~1.7m west of footprint.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002430.py
model_file: models/montana/ravalli/models-by-gers/50974928-6cfd-46f8-9219-887d5f323802.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.11325916666667
  lat: 46.31275967777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000090000009372f7393e875cc0795ff0c407284740ec7541333e875cc0428875f4092847402c00d75f40875cc0fbc10a010a284740f75f426040875cc0781101e209284740af377bb141875cc0488d64ea09284740a9328cbb41875cc07a1d71c80628474063d4b5f63e875cc0d925aab7062847400fd65af33e875cc0611d22c9072847409372f7393e875cc0795ff0c407284740
  bbox:
  - -114.113387
  - 46.312705
  - -114.1131714
  - 46.3128053
  index_anchor_offset_m: 1.87
---

# 80002430 — Brooks Hotel

Off East Side Hwy., Corvallis, Ravalli County, Montana.

Status **finished**. GERS `50974928-6cfd-46f8-9219-887d5f323802`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002430.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- intricate complex Queen Anne features, fashioned in wood and highlighted by the contrasting white and yellow paint scheme
- two and one-half stories, set high upon a sandstone foundation
- Large gable ends project from the west, north and south facades
- front gable has a second story projecting bay
- southern facade is half hexagonal, two-story bay with a tent roof
- L-shaped porch with a gable graces the entrance on the Northwest corner

## Footprint mismatch

Minor: footprint 16.6x11.1m with SE notch used as outer bounds; main block inset W/N for tower+porch, east wing+screened porch fill NE protrusion, south hex bay flush with south edge; porch steps extend ~1.7m west of footprint.

## Gaps

- Curvilinear bargeboards, pendants, spindle ornament simplified to trim bands/rails
- Polygonal turret(s) beyond NW round tower and south hex bay not separately resolved from photos
- South hex bay position/upper porch inferred from text (no south photo); east wing/screened porch from pp.3,5
- Heights by photo proportion; Overture ML 5.33m treated as mean
- Porch steps project west beyond footprint

## Judge / review summary

_No judge/review summary recorded in index.yaml._
