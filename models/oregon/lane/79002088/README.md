---
nrhp_ref: '79002088'
nrhp_refs_all:
- '79002088'
name: Campbell, Robert E., House
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 890 Aspen Dr.
gers_id: 51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa
status: finished
publishable: true
held_reason: null
lon: -123.04292823333334
lat: 44.053676644444444
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002088
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.1/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/lane/models-by-gers/51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.04292823333334
  lat: 44.053676644444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000009000000579cc5e6bec25ec0821fd5b0df0646409e7939ecbec25ec0e0c5b1e4e00646408c643497c0c25ec0d48dc1d4e00646404487c091c0c25ec00ba7bba1df064640cd847016c0c25ec0f364eda5df064640b00fa100c0c25ec0ccc9d5d9da064640c3b178fbbdc25ec02b0021edda064640e0264811bec25ec0529b38b9df064640579cc5e6bec25ec0821fd5b0df064640
  bbox:
  - -123.0430048
  - 44.0535538
  - -123.0428456
  - 44.0537382
  index_anchor_offset_m: 3.75
---

# 79002088 — Campbell, Robert E., House

890 Aspen Dr., Springfield, Lane County, Oregon.

Status **finished**. GERS `51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Polygon oversize ~194m2 vs T plan+porches; fit borderline 2.5

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.1/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Lane | 890 Aspen Dr., Springfield
Match: GERS 51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa (previous 51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa) distanceM 7.3 areaM2 193.9 12.7x20.5m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 51b021f9 contains exact 890 Aspen St, T-stepped polygon articulates main+wing vs 108m2 ground floor+porches, oversize labelled Nearest neighbours 17m+ rejected other houses

Evidence: Gothic Revival T-form shiplap main 16x20ft E gable lancet entry porch N wing 15x40ft 4/4 sash ornate brick chimneys
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002088.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002088.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/79002088-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3, 3, 3.5, 3.5, 2.5) mean 3.1. Footprint-fit >=2.5 required to publish.

### Gaps
- Polygon oversize ~194m2 vs T plan+porches; fit borderline 2.5

Result: finished models/oregon/lane/models-by-gers/51b021f9-ff7f-48bf-8a7a-d1f019e4c2aa.gltf bytes=57555 sha256=5e5eb00dde053ca1381c2593b2dbe882b81d54d05175a2b8460fd1c54090194b
