---
nrhp_ref: '82001506'
nrhp_refs_all:
- '82001506'
name: Nininger, Amos and Vera, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 80 Hargadine St.
gers_id: d22edcda-a2e0-49b5-b1ed-529476b79e7c
status: finished
publishable: true
held_reason: null
lon: -122.71480614
lat: 42.1954222
eave_height_m: 4.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001506
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/d22edcda-a2e0-49b5-b1ed-529476b79e7c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71480614
  lat: 42.1954222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000006907b710bfad5ec065abcb290119454028d6a9f2bdad5ec0d396845506194540b0e18edcbfad5ec0dfe2e13d07194540f1129cfac0ad5ec070f72812021945406907b710bfad5ec065abcb2901194540
  bbox:
  - -122.7149035
  - 42.195348
  - -122.7147185
  - 42.1955335
  index_anchor_offset_m: 2.09
---

# 82001506 — Nininger, Amos and Vera, House

80 Hargadine St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `d22edcda-a2e0-49b5-b1ed-529476b79e7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Oversize merges outbuilding/yard mass, assumptive

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS d22edcda-a2e0-49b5-b1ed-529476b79e7c (all modelled GERS ['d22edcda-a2e0-49b5-b1ed-529476b79e7c']) assumptive, old GERS d22edcda-a2e0-49b5-b1ed-529476b79e7c
Rejection/reassignment/lobe evidence:
- LOBE old d22edcda contains exact 80 Hargadine 186m2 vs 139m2 incl veranda
- e57f8964 contains 102 S Pioneer rejected despite NRHP point inside; 106 rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001506.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001506.pdf (cache conflation/oregon-jackson-marion/cache/82001506-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Tudor Bungalow concrete block 1.5st 30x50ft incl veranda double-tier wrap veranda half-timber gables 3 chimneys

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=4 materials=3.5 footprintFit=3 mean=3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Oversize merges outbuilding/yard mass, assumptive

Result: finished models/oregon/jackson/models-by-gers/d22edcda-a2e0-49b5-b1ed-529476b79e7c.gltf bytes=59700 sha256=118d7b0f6b2771f2e7599d8897e4f6ec1cdcce1fabd8c85403e7171f9dacee3e
