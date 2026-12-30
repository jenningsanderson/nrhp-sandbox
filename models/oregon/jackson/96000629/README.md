---
nrhp_ref: '96000629'
nrhp_refs_all:
- '96000629'
name: Medford Southern Pacific Railroad Passenger Depot
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 147 N. Front St.
gers_id: 3c575643-edaf-475c-8df7-f76bf7196733
status: finished
publishable: true
held_reason: null
lon: -122.87472690000001
lat: 42.3275412
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000629
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/3c575643-edaf-475c-8df7-f76bf7196733.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87472690000001
  lat: 42.3275412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000d00000085d61e51fcb75ec0ddb64a0bf22945406cedd863fdb75ec006161b4ef4294540957abbcaffb75ec09694bbcff129454030e6f8b2feb75ec0743ada82ef29454084296fecfeb75ec02c184b47ef294540c198e3cbfab75ec07eed4f98e6294540d390a79bfab75ec060d4a4cae6294540ce323097f9b75ec0266607a6e429454052a7f22cf7b75ec07ea59828e7294540c3459330f8b75ec0fad4b14ae92945405dc53df1f7b75ec0e8f3f68ce929454067333d17fcb75ec0ba98b047f229454085d61e51fcb75ec0ddb64a0bf2294540
  bbox:
  - -122.8749873
  - 42.3272903
  - -122.8744614
  - 42.3277681
  index_anchor_offset_m: 1.34
---

# 96000629 — Medford Southern Pacific Railroad Passenger Depot

147 N. Front St., Medford, Jackson County, Oregon.

Status **finished**. GERS `3c575643-edaf-475c-8df7-f76bf7196733`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Central length oversize merged, assumptive lobe; eaves in polygon

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 3c575643-edaf-475c-8df7-f76bf7196733 (all modelled GERS ['3c575643-edaf-475c-8df7-f76bf7196733']) assumptive, old GERS 3c575643-edaf-475c-8df7-f76bf7196733
Rejection/reassignment/lobe evidence:
- LOBE old 3c575643 contains exact 147 N Front named Old Spaghetti Factory 903m2 vs 562m2 walls
- 142 N Front candidate rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000629.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000629.pdf (cache conflation/oregon-jackson-marion/cache/96000629-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 1910 depot central 48x64ft8 + wings 34ft4, 48x126ft, red terra-cotta hip 7ft eaves stucco/brick

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=4 footprintFit=2.5 mean=3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Central length oversize merged, assumptive lobe; eaves in polygon

Result: finished models/oregon/jackson/models-by-gers/3c575643-edaf-475c-8df7-f76bf7196733.gltf bytes=82060 sha256=35ffabda76430fd4d466dd62abc326a5c31b21728a780075e7ea7a458db6c47e
