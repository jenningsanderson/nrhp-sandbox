---
nrhp_ref: '82003722'
nrhp_refs_all:
- '82003722'
name: Macksburg Lutheran Church
state: oregon
county: Clackamas
county_slug: clackamas
city: Canby
address: 10210 S. Macksburg Rd.
gers_id: 022572d4-16b0-44ee-ad5c-248b87165a64
status: finished
publishable: true
held_reason: null
lon: -122.65692265555556
lat: 45.2134553
eave_height_m: 4.3
total_height_m: 14.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003722
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 661, ''textChurchAreaM2'': 170, ''note'': ''L-shaped polygon:
    north lobe 12.7x24m contains church; south east-west block 27.5x12.8m is parsonage/other buildings,
    not modelled''}'
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/clackamas/models-by-gers/022572d4-16b0-44ee-ad5c-248b87165a64.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.65692265555556
  lat: 45.2134553
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000009000000287cb60e0eaa5ec0adb882b7519b4640e7ba3a110eaa5ec0ea9a24f14d9b46408538205308aa5ec01a1fc1e84d9b4640fc99305008aa5ec047d96cf6519b4640f61e78c608aa5ec0dc9843f7519b46404301dbc108aa5ec0a3af20cd589b4640d00e13680baa5ec0f6ad7bd0589b464018ec866d0baa5ec0c4fa50b3519b4640287cb60e0eaa5ec0adb882b7519b4640
  bbox:
  - -122.6571086
  - 45.2133151
  - -122.6567574
  - 45.2136479
  index_anchor_offset_m: 1.75
---

# 82003722 — Macksburg Lutheran Church

10210 S. Macksburg Rd., Canby, Clackamas County, Oregon.

Status **finished**. GERS `022572d4-16b0-44ee-ad5c-248b87165a64`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

{'footprintAreaM2': 661, 'textChurchAreaM2': 170, 'note': 'L-shaped polygon: north lobe 12.7x24m contains church; south east-west block 27.5x12.8m is parsonage/other buildings, not modelled'}

## Gaps

- South block not modelled; shared polygon split/redraw still needed for clean GERS
- Belfry/spire heights photo proportions

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Clackamas | 10210 S. Macksburg Rd., Canby
Match: GERS 022572d4-16b0-44ee-ad5c-248b87165a64 (previous 022572d4-16b0-44ee-ad5c-248b87165a64) distanceM 0.0 areaM2 660.7 27.5x36.9m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 022572d4 named Macksburg Lutheran Church, place inside, point inside; polygon L: north lobe 12.8x24m delineated vs south E-W block 27.5x13.7m parsonage/other rejected as non-historic mass Church modelled at text dims 7.9x21.9m centred in north lobe only (lobe rule); cb5b0179 122m2 30.8m E rejected preschool/other

Evidence: Rural Gothic shiplap church main 26x40ft steep gable 4 triangular-arch windows/side, belfry+spire+cross N gable, 1965 narthex, 1929 S addition
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003722.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003722.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/82003722-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3.5, 4, 3.5, 3) mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- South block not modelled; shared polygon split/redraw still needed for clean GERS
- Belfry/spire heights photo proportions

Result: finished models/oregon/clackamas/models-by-gers/022572d4-16b0-44ee-ad5c-248b87165a64.gltf bytes=47962 sha256=9dd0f78f4d8bea2765f8d89b23ce569637c169941ca6b03ffad20fdc40fafd1f
