---
nrhp_ref: '83002158'
nrhp_refs_all:
- '83002158'
name: Alpha Tau Omega Fraternity House (Old)
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1143 Oak St.
gers_id: 44c94e07-102d-45e5-989c-0e1c4c0e56ba
status: finished
publishable: true
held_reason: null
lon: -123.09085308571427
lat: 44.04727225714286
eave_height_m: 7.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002158
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 354m2 vs nomination 30x75ft=209m2 and NRHP point 16.7m from footprint;
    likely merges porch/neighbouring volume, rematch/split needed
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.0/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/lane/models-by-gers/44c94e07-102d-45e5-989c-0e1c4c0e56ba.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09085308571427
  lat: 44.04727225714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000e00000058e20165d3c55ec0e92807b309064640197be530cec55ec0a8678bb509064640ae3abc31cec55ec0d669ee320d064640c6ec1b4ecfc55ec0d669ee320d064640c6ec1b4ecfc55ec0768fc7670d064640c6ec1b4ecfc55ec017b5a09c0d064640c6ec1b4ecfc55ec0579ef64a0f064640a258b8f6cfc55ec0579ef64a0f064640d7f84cf6cfc55ec070fa69920e06464006329644d1c55ec0467bbc900e0646407172bf43d1c55ec017b5a09c0d0646403cd22a44d1c55ec041aa17320d064640eda1d865d3c55ec0172b6a300d06464058e20165d3c55ec0e92807b309064640
  bbox:
  - -123.0910277
  - 44.047171
  - -123.0907099
  - 44.0473417
  index_anchor_offset_m: 4.07
---

# 83002158 — Alpha Tau Omega Fraternity House (Old)

1143 Oak St., Eugene, Lane County, Oregon.

Status **finished**. GERS `44c94e07-102d-45e5-989c-0e1c4c0e56ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

HELD footprint 354m2 vs nomination 30x75ft=209m2 and NRHP point 16.7m from footprint; likely merges porch/neighbouring volume, rematch/split needed

## Gaps

- North strip not modelled; point offset labelled

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.0/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Lane | 1143 Oak St., Eugene
Match: GERS 44c94e07-102d-45e5-989c-0e1c4c0e56ba (previous 44c94e07-102d-45e5-989c-0e1c4c0e56ba) distanceM 16.7 areaM2 353.6 25.4x18.9m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 44c94e07 contains exact 1143 Oak St x3; south block 25.4x11.8m delineated vs 22.9x9.1m house+porch, north strip rejected neighbouring/porch mass; NRHP point 16.7m S labelled Aurora Building/First Christian Church named rejected

Evidence: 2.5st Craftsman concrete block 30x75ft E-W hip bell-cast dormers faces W Oak wraparound porch
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002158.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002158.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/83002158-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3, 3, 3, 2.5) mean 3.0. Footprint-fit >=2.5 required to publish.

### Gaps
- North strip not modelled; point offset labelled

Result: finished models/oregon/lane/models-by-gers/44c94e07-102d-45e5-989c-0e1c4c0e56ba.gltf bytes=31715 sha256=a683143913caddaf1bdd430a7893f7fa7c294e802ad1aa49b5eac7064b4ff448
