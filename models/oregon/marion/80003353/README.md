---
nrhp_ref: '80003353'
nrhp_refs_all:
- '80003353'
name: Geer, R. C., Farmhouse
state: oregon
county: Marion
county_slug: marion
city: Salem
address: E of Salem at 12390 Sunnyview Rd.
gers_id: 4d2556f2-1052-4c01-9031-59cb13d7d6b7
status: finished
publishable: true
held_reason: null
lon: -122.80730243636363
lat: 44.9411367
eave_height_m: 5.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003353
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/marion/models-by-gers/4d2556f2-1052-4c01-9031-59cb13d7d6b7.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.80730243636363
  lat: 44.9411367
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000008a7a1c61acb35ec0da9bce047978464047c7d5c8aeb35ec0aae91fe97878464024360eabaeb35ec077baf3c4737846408c417111a9b35ec03c5a8b05747846406efab31fa9b35ec0f3a1557776784640c25a6bdea7b35ec06a1a6f867678464086b5e7e8a7b35ec0106d1162787846408698a663a9b35ec06f754a5178784640745bc75da9b35ec0f9bab14577784640fbbf3456acb35ec0220c4d23777846408a7a1c61acb35ec0da9bce0479784640
  bbox:
  - -122.807543
  - 44.941033
  - -122.8071209
  - 44.9411932
  index_anchor_offset_m: 5.96
---

# 80003353 — Geer, R. C., Farmhouse

E of Salem at 12390 Sunnyview Rd., Salem, Marion County, Oregon.

Status **finished**. GERS `4d2556f2-1052-4c01-9031-59cb13d7d6b7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Lobe delineation assumptive within farmstead polygon

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.3/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 4d2556f2-1052-4c01-9031-59cb13d7d6b7 (all modelled GERS ['4d2556f2-1052-4c01-9031-59cb13d7d6b7']) assumptive, old GERS 4979e1d9-786c-4f3d-af2d-568e8add3d26
Rejection/reassignment/lobe evidence:
- REASSIGNED/LOBE 4d2556f2 contains exact 12390 Sunnyview 414m2 farmstead mass, farmhouse lobe modelled
- Old 4979e1d9 68m2 fragment rejected; neighbour rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003353.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003353.pdf (cache conflation/oregon-jackson-marion/cache/80003353-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Federal 2st front wing 36ft + 1.5st back wing total 63ft shiplap gables embracing porch

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=3.5 footprintFit=2.5 mean=3.3. Footprint-fit >=2.5 required to publish.

### Gaps
- Lobe delineation assumptive within farmstead polygon

Result: finished models/oregon/marion/models-by-gers/4d2556f2-1052-4c01-9031-59cb13d7d6b7.gltf bytes=57678 sha256=ec705da3243284634a9bafec58fe90c69c457aa5a38ce2b0ec5abed32a8b63fa
