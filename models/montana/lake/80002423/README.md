---
nrhp_ref: '80002423'
nrhp_refs_all:
- '80002423'
name: Polson Feed Mill
state: montana
county: Lake
county_slug: lake
city: Polson
address: 501 Main St.
gers_id: a2b9415b-37a3-4dba-8197-89148aba6858
status: finished
publishable: true
held_reason: null
lon: -114.16224157777778
lat: 47.69108683333334
eave_height_m: 4.43
total_height_m: 7.92
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002423
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Stepped OSM polygon 31x25m (NE arm + SW arm, NW quadrant empty) used as envelope;
    complex sculpted as warehouse/office/hopper/grain-dump/shed/NE wing blocks inside it with connecting
    links. NW emptiness makes complex read as two clusters from NW — inherent to polygon, internal divisions
    inferred and flagged.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002423.py
model_file: models/montana/lake/models-by-gers/a2b9415b-37a3-4dba-8197-89148aba6858.gltf
index: models/montana/lake/index.yaml
anchor:
  lon: -114.16224157777778
  lat: 47.69108683333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000900000003c70a23628a5cc0aa45443179d84740ec843c27628a5cc0821abe8575d84740614d0a98658a5cc05396218e75d84740614d0a98658a5cc01900aab871d84740d4426e2b628a5cc0498446b071d84740d4426e2b628a5cc0d1eb4fe273d8474017b435c75e8a5cc00070ecd973d847402ff603c35e8a5cc0aa45443179d8474003c70a23628a5cc0aa45443179d84740
  bbox:
  - -114.1624508
  - 47.6909695
  - -114.1620338
  - 47.6911985
  index_anchor_offset_m: 2.8
---

# 80002423 — Polson Feed Mill

501 Main St., Polson, Lake County, Montana.

Status **finished**. GERS `a2b9415b-37a3-4dba-8197-89148aba6858`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002423.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- building consists of multiple sides and roof levels
- Originally the grain warehouse was a long, one story structure with a false front
- two story addition was attached to the main building on the eastern side to house the feed mill
- small shed-roofed addition was built to abutt the two story addition
- 1 x 8 shiplap siding
- exterior of the north side of the office has a squared off false front extending to the top of the roof

## Footprint mismatch

Stepped OSM polygon 31x25m (NE arm + SW arm, NW quadrant empty) used as envelope; complex sculpted as warehouse/office/hopper/grain-dump/shed/NE wing blocks inside it with connecting links. NW emptiness makes complex read as two clusters from NW — inherent to polygon, internal divisions inferred and flagged.

## Gaps

- Internal block divisions within stepped polygon inferred from text/photos; exact partition walls/roof-level boundaries not surveyed
- Monitor/cupola band-window block from photos pp.3,5; text does not describe it explicitly
- Boarded openings modeled as pale panels per 1980 photos; original sash behind boards unknown
- Eave 2.75m = 9ft wall text, total 7.92m = 26ft hopper text (monitor top); Overture 4.43m ML average not used
- Grain-dump concrete structure, interior hoppers/flooring not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
