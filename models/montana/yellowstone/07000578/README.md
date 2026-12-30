---
nrhp_ref: 07000578
nrhp_refs_all:
- 07000578
name: Ruth, Harold and Marion, House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 111 Emerald Dr.
gers_id: 6dc38878-1e2f-4fe7-8928-6f8727af9c3e
status: finished
publishable: true
held_reason: null
lon: -108.48426260000001
lat: 45.805857
eave_height_m: 5.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000578
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: OSM footprint is a simplified 26.9x9.9m rectangle with no cant, porches or north
    extension; evidence form (canted east section, facade porch, enclosed NW porch, north gable extension)
    sculpted inside it, cant approximated. Manifest match is provisional/low confidence - identity rests
    on address/coords and form agreement, flagged.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07000578.py
model_file: models/montana/yellowstone/models-by-gers/6dc38878-1e2f-4fe7-8928-6f8727af9c3e.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.48426260000001
  lat: 45.805857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000032207bbdfb1e5bc0a5bdc11726e746409a0645f3001f5bc06823d74d29e74640dbdb2dc9011f5bc07bf65ca626e7464073f56393fc1e5bc0890cab7823e7464032207bbdfb1e5bc0a5bdc11726e74640
  bbox:
  - -108.484484
  - 45.80577
  - -108.484115
  - 45.805948
  index_anchor_offset_m: 2.86
---

# 07000578 — Ruth, Harold and Marion, House

111 Emerald Dr., Billings, Yellowstone County, Montana.

Status **finished**. GERS `6dc38878-1e2f-4fe7-8928-6f8727af9c3e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000578.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1-story Western Ranch-style residence with a low-pitched gable roof
- rough-sawn vertical board-and-batten cedar siding throughout
- decorative pyramid-roof enclosed cupola to the west of the chimney on the gable ridge
- The porch has a flagstone floor and runs approximately half the length of the house on the facade
- The east end of the house is slightly canted to the southeast
- A dove cote with seven round openings located in two levels

## Footprint mismatch

OSM footprint is a simplified 26.9x9.9m rectangle with no cant, porches or north extension; evidence form (canted east section, facade porch, enclosed NW porch, north gable extension) sculpted inside it, cant approximated. Manifest match is provisional/low confidence - identity rests on address/coords and form agreement, flagged.

## Gaps

- Photos PDF is NPS not-yet-digitized placeholder; photos viewed embedded in nomination Text PDF pp.22-24 (historic B/W, c.1957-1965).
- Dog kennel (contributing structure ~100 yards east) NOT modeled; residence only.
- Datum is garage floor with main floor raised 2.4m for slope; on flat terrain the sage foundation skirt reads taller than in photos where grade/vegetation bury it.
- Total 8.9m includes cupola; eave 5.6m/ridge 7.35m above garage datum inferred from photos (no Overture height).
- Diamond mullions, brackets and dove-cote openings simplified; interior flagstone fireplace not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
