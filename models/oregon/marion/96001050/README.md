---
nrhp_ref: '96001050'
nrhp_refs_all:
- '96001050'
name: Victor Point School
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 1175 Victor Point Rd., SE
gers_id: 8c75920a-5e2d-41f9-a926-eb7962cbad29
status: finished
publishable: true
held_reason: null
lon: -122.75521140000001
lat: 44.9163384
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001050
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.9/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/marion/models-by-gers/8c75920a-5e2d-41f9-a926-eb7962cbad29.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.75521140000001
  lat: 44.9163384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000000fb4024356b05ec016889e9449754640884cf91054b05ec016889e9449754640884cf91054b05ec0f14927124c7546400fb4024356b05ec0f14927124c7546400fb4024356b05ec016889e9449754640
  bbox:
  - -122.755265
  - 44.916308
  - -122.755131
  - 44.916384
  index_anchor_offset_m: 1.35
---

# 96001050 — Victor Point School

1175 Victor Point Rd., SE, Silverton, Marion County, Oregon.

Status **finished**. GERS `8c75920a-5e2d-41f9-a926-eb7962cbad29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Address across road assumptive (1156 vs 1175)

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.9/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 8c75920a-5e2d-41f9-a926-eb7962cbad29 (all modelled GERS ['8c75920a-5e2d-41f9-a926-eb7962cbad29']) assumptive, old GERS f9295f77-4009-40e3-ba42-9f22d3792483
Rejection/reassignment/lobe evidence:
- REASSIGNED 8c75920a 89m2 8.4x10.6m contains 1156 Victor Point across road vs 7.3x9.8m
- Old f9295f77 named Victor Point Elementary modern school rejected; fragment rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001050.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001050.pdf (cache conflation/oregon-jackson-marion/cache/96001050-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 1889 one-room front-gabled 24x32ft west vestibule rock-pier shiplap pent hood tall sash north bank

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=4 openingsBays=4 features=4 materials=3.5 footprintFit=4 mean=3.9. Footprint-fit >=2.5 required to publish.

### Gaps
- Address across road assumptive (1156 vs 1175)

Result: finished models/oregon/marion/models-by-gers/8c75920a-5e2d-41f9-a926-eb7962cbad29.gltf bytes=38688 sha256=43bcaa80e1ba8fdee43c29705cecf57d8f742a73af98d749b7ac2cade55768d3
