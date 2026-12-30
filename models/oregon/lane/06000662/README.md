---
nrhp_ref: '06000662'
nrhp_refs_all:
- '06000662'
name: Marx--Schaefers House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1718 Lincoln St.
gers_id: 3227ba9f-3b87-40a1-a92e-6604ac83ecc6
status: finished
publishable: true
held_reason: null
lon: -123.09739960666666
lat: 44.04093027333333
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000662
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged-garage
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/lane/models-by-gers/3227ba9f-3b87-40a1-a92e-6604ac83ecc6.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09739960666666
  lat: 44.04093027333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000f0000008dcf64ff3cc65ec052f932ac3d054640693b01a83dc65ec01038b7ae3d0546405d1a1aaa3dc65ec08ee9094b3c05464081c586133dc65ec0646a5c493c05464040040b163dc65ec0717a72a83a054640b3582f2b39c65ec0e2bf8a9d3a0546402aba3f2839c65ec0702c83c53c0546400654eef439c65ec02e6b07c83c054640dcd440f339c65ec0b18ba2073e05464023f433f53ac65ec06fca260a3e0546408e345df43ac65ec05d4590943e054640581b63273cc65ec0b043eb973e054640237bce273cc65ec06ff8382e3e054640f90f8efe3cc65ec02e37bd303e0546408dcf64ff3cc65ec052f932ac3d054640
  bbox:
  - -123.0975137
  - 44.0408513
  - -123.0972386
  - 44.0409727
  index_anchor_offset_m: 3.34
---

# 06000662 — Marx--Schaefers House

1718 Lincoln St., Eugene, Lane County, Oregon.

Status **finished**. GERS `3227ba9f-3b87-40a1-a92e-6604ac83ecc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

footprint-oversize-merged-garage

## Gaps

- East strip not modelled; shared polygon split needed

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

County: Lane | 1718 Lincoln St., Eugene
Match: GERS 3227ba9f-3b87-40a1-a92e-6604ac83ecc6 (previous 3227ba9f-3b87-40a1-a92e-6604ac83ecc6) distanceM 6.8 areaM2 230.1 22.0x13.5m latest Overture 2026-12-16.0 +1km envelope
Rejection/reassignment/lobe: Current 3227ba9f contains exact 1718 Lincoln St; elongated 230m2 polygon west block ~13x13.2m delineated square house, east strip rejected garage/adjacent merged mass c75e0355 58.8m2 rejected garage-scale; c7384f2f 1744 Lincoln rejected neighbour

Evidence: 1.5st Craftsman square-plan weatherboard side gable E dormer 6 casements E porch grouped posts 6/1 sash brick chimneys, detached garage
Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000662.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000662.pdf (cache conflation/oregon-clackamas-lane-yamhill/cache/06000662-*.pdf, text read, photos viewed; embedded-photo label where applicable)

### Iterations
- render1 bespoke re-sculpt from text/photos rooted in latest footprint/delineated lobe
- render2 same-agent critical judge fix (see script JUDGE r1 comment)

### Critical judge (same-agent, depth 2/2 — NOT independent review)
Scores /5 massingRoof/openingsBays/features/materials/footprintFit: (3.5, 3.5, 3.5, 3.5, 3) mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- East strip not modelled; shared polygon split needed

Result: finished models/oregon/lane/models-by-gers/3227ba9f-3b87-40a1-a92e-6604ac83ecc6.gltf bytes=23292 sha256=926cbcd4d7151c34443af9204bb1726159dadb6d87c2740250640e83594f97e7
