---
nrhp_ref: '82003737'
nrhp_refs_all:
- '82003737'
name: Farrar Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 351-373 State St.
gers_id: 35870537-669f-44ff-a3fb-6b20007007e7
status: finished
publishable: true
held_reason: null
lon: -123.03941835999998
lat: 44.94036592
eave_height_m: 5.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003737
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.8/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/marion/models-by-gers/35870537-669f-44ff-a3fb-6b20007007e7.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03941835999998
  lat: 44.94036592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000255ef98788c25ec0f5cf1d0e5c7846402e196c8f83c25ec01a0e959059784640c4995fcd81c25ec0347ff1b16078464097642eba86c25ec07a81a32e63784640255ef98788c25ec0f5cf1d0e5c784640
  bbox:
  - -123.0395832
  - 44.9402333
  - -123.0391725
  - 44.9405268
  index_anchor_offset_m: 3.59
---

# 82003737 — Farrar Building

351-373 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `35870537-669f-44ff-a3fb-6b20007007e7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Shopfront detail simplified

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.8/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 35870537-669f-44ff-a3fb-6b20007007e7 (all modelled GERS ['35870537-669f-44ff-a3fb-6b20007007e7']) assumptive, old GERS 37a3cab8-7168-4c05-acb1-a4edbe370f0c
Rejection/reassignment/lobe evidence:
- REASSIGNED 35870537 648m2 25.4x25.7m contains 363-367 State vs 25.0x24.4m
- Old 37a3cab8 named Gray Building contains 393 rejected; 381 rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003737.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003737.pdf (cache conflation/oregon-jackson-marion/cache/82003737-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 1st brick 82x80ft 4 shop bays plate glass recessed entries canopy pilasters galvanized cornice skylights

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=4 openingsBays=4 features=3.5 materials=3.5 footprintFit=4 mean=3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Shopfront detail simplified

Result: finished models/oregon/marion/models-by-gers/35870537-669f-44ff-a3fb-6b20007007e7.gltf bytes=53872 sha256=d188643316ccfcc174a0ed811192d00de617bd79c036fd8bba29af11cd0f8154
