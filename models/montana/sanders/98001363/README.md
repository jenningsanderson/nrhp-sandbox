---
nrhp_ref: '98001363'
nrhp_refs_all:
- '98001363'
name: Symes Hotel
state: montana
county: Sanders
county_slug: sanders
city: Hot Springs
address: 209 N. Wall St.
gers_id: 6a21d400-2a3a-4336-ad30-b8a2f4d6dbda
status: finished
publishable: true
held_reason: null
lon: -114.67205344999999
lat: 47.610330966666666
eave_height_m: 4.79
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001363
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Polygon includes main E-W bar + long north rear wing + 22m narrow south protrusion;
    south protrusion modeled as porte-cochere/solarium + open carport canopy, not solid wing (length suspect/merged).
    Separate contributing boiler/laundry, coal shed, garage/workshop, garage and six tourist cabins not
    in polygon, not modeled.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001363.py
model_file: models/montana/sanders/models-by-gers/6a21d400-2a3a-4336-ad30-b8a2f4d6dbda.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -114.67205344999999
  lat: 47.610330966666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001200000023febc0402ab5cc05b41d3122bce474081423d7d04ab5cc0cc86eb072bce4740e64f656204ab5cc04310316f1fce47407477425406ab5cc07394cd661fce474032b6c65606ab5cc04352b06b20ce47408b54185b08ab5cc072d64c6320ce4740c6f99b5008ab5cc0ceeb3eb61bce47403f259d3704ab5cc06fe305c71bce4740930cef2804ab5cc06695e35f15ce4740b78ce5a702ab5cc00d92996615ce4740e7278bb102ab5cc052ea37b819ce474064a593b602ab5cc051ca5af91bce4740ea6ae168fdaa5cc06f3f2a0f1cce474025276e70fdaa5cc031d351691fce47400d553195feaa5cc0b45549641fce474036d4de96feaa5cc01977de2120ce47401dcbbbea01ab5cc037be9b1320ce474023febc0402ab5cc05b41d3122bce4740
  bbox:
  - -114.672385
  - 47.6100273
  - -114.6717169
  - 47.6106895
  index_anchor_offset_m: 3.33
---

# 98001363 — Symes Hotel

209 N. Wall St., Hot Springs, Sanders County, Montana.

Status **finished**. GERS `6a21d400-2a3a-4336-ad30-b8a2f4d6dbda`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001363.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Spanish mission-influenced curvilinear parapets hid the gable ends
- Quatrefoil designed glazing set in round openings
- double-bay porte-cochere with massive square columns
- second story was added over the central and west wings
- solarium with multi-paned double-hung windows was built on top of the porte cochere
- concrete T-beam carport was added to the front of the porte-cochere

## Footprint mismatch

Polygon includes main E-W bar + long north rear wing + 22m narrow south protrusion; south protrusion modeled as porte-cochere/solarium + open carport canopy, not solid wing (length suspect/merged). Separate contributing boiler/laundry, coal shed, garage/workshop, garage and six tourist cabins not in polygon, not modeled.

## Gaps

- South carport protrusion length/identity in polygon uncertain
- Curvilinear parapet approximated by stepped strips; quatrefoil as disc with cross bars
- Signs blank panels, no lettering
- Hexagonal roof tiles as plain roof color; roofs mostly parapet-hidden in photos
- Rear porch bay rhythm estimated from photos pp.7,9

## Judge / review summary

_No judge/review summary recorded in index.yaml._
