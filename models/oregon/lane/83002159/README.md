---
nrhp_ref: '83002159'
nrhp_refs_all:
- '83002159'
name: Springfield General Hospital
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 846 F St.
gers_id: 40a0a9f3-ab2c-4759-8663-95666dd42445
status: finished
publishable: true
held_reason: null
lon: -123.01435402857143
lat: 44.051665771428574
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002159
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: footprint oversize
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.2/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/lane/models-by-gers/40a0a9f3-ab2c-4759-8663-95666dd42445.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.01435402857143
  lat: 44.051665771428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 010300000001000000070000002956b208eac05ec0d06adcf6980646406b0025f4e9c05ec0198ee733a0064640d50c045cebc05ec0ea094b3ca0064640ff8bb15debc05ec061ca1bbb9f064640c8a0c9b4ecc05ec031467fc39f06464028d714c8ecc05ec0dba2cc06990646402956b208eac05ec0d06adcf698064640
  bbox:
  - -123.014452
  - 44.0515431
  - -123.0142794
  - 44.051765
  index_anchor_offset_m: 1.84
---

# 83002159 — Springfield General Hospital

846 F St., Springfield, Lane County, Oregon.

Status **finished**. GERS `40a0a9f3-ab2c-4759-8663-95666dd42445`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint oversize

## Gaps

- Oversize/rear addition merged labelled

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.2/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Lane | 846 F St., Springfield
Match: GERS 40a0a9f3-ab2c-4759-8663-95666dd42445 (previous 40a0a9f3-ab2c-4759-8663-95666dd42445) distanceM 0.0 areaM2 318.5 13.8x24.6m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 40a0a9f3 named Pollard House Apartments contains exact 846 F St x3 + Springfield General Hospital place, point inside; 318m2 vs 198m2+veranda/rear addition, notch articulates rear mass 51710782/6e1408e6 exact-address-near rejected adjacent apartment masses

Evidence: 1914 2st shiplap hospital 38x56ft cross gables full-width 2st S veranda brackets
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002159.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002159.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/83002159-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3, 3.5, 3.5, 2.5) mean 3.2. Footprint-fit >=2.5 required to publish.

### Gaps
- Oversize/rear addition merged labelled

Result: finished models/oregon/lane/models-by-gers/40a0a9f3-ab2c-4759-8663-95666dd42445.gltf bytes=29955 sha256=9eb025d7df3943b500f476715761a6297d42e36389070e2e8b415d4af70a51b4
