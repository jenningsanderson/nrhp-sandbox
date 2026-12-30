---
nrhp_ref: '88001115'
nrhp_refs_all:
- '88001115'
name: Lucas, Robert and Ruth, House and Mary E. Rose House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 59, 77 Sixth St.
gers_id: f3635a16-d0b9-4263-8750-856c15de67cc
status: finished
publishable: true
held_reason: null
lon: -122.70597147777777
lat: 42.19478311666667
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001115
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 2
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/f3635a16-d0b9-4263-8750-856c15de67cc.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.70597147777777
  lat: 42.19478311666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000001200000094a69c8a2fad5ec0b0e2f9b1ee184540775fdf982fad5ec02d04de6eee18454071a2a7122fad5ec092e3f32fee184540dcb4beed2ead5ec05c2c561eee184540652838062ead5ec0f261f6b2ed184540b3c57fcb2dad5ec0c2af4797ed184540cbaec5b82cad5ec0ce2fef16ed184540199128b42cad5ec0eca4be2ced1845404e31bdb32cad5ec0eca4be2ced1845403765b84b2cad5ec05669e624ef18454043869f492cad5ec0bba4202eef184540b2bf47582fad5ec07fb4498ff018454065f4ed6e2fad5ec014eae923f018454041d3b77130ad5ec038eede9bf018454017b02eb830ad5ec0d314014eef184540a04e1ebb30ad5ec0f15bbe3fef1845402f826b932fad5ec098a02bb6ee18454094a69c8a2fad5ec0b0e2f9b1ee184540
  bbox:
  - -122.7060993
  - 42.1947354
  - -122.7058281
  - 42.1948428
  index_anchor_offset_m: 1.69
---

# 88001115 — Lucas, Robert and Ruth, House and Mary E. Rose House

59, 77 Sixth St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `f3635a16-d0b9-4263-8750-856c15de67cc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- 77 polygon oversize 227m2 merges rear mass
- Mirror detailing simplified

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS f3635a16-d0b9-4263-8750-856c15de67cc (all modelled GERS ['f3635a16-d0b9-4263-8750-856c15de67cc', '8e18be63-a14b-4f4c-bafc-a93d044056f4']) assumptive, old GERS eacb0fb7-7fca-47b7-a4b7-bedb43ced708
Rejection/reassignment/lobe evidence:
- PAIR f3635a16 contains 59 6th + 8e18be63 contains 77 6th, both exact addresses
- Old eacb0fb7 55m2 fragment at 65 6th rejected; GERS=59, 77 GERS in metadata

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001115.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001115.pdf (cache conflation/oregon-jackson-marion/cache/88001115-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Mirror pair 2.5st tri-gabled ell Queen Anne wrap verandas shingle gables oriel

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=3.5 footprintFit=3 mean=3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- 77 polygon oversize 227m2 merges rear mass
- Mirror detailing simplified

Result: finished models/oregon/jackson/models-by-gers/f3635a16-d0b9-4263-8750-856c15de67cc.gltf bytes=144796 sha256=4c605596c66a5a00dd4ed3bcdadb9070bedede4a46a2913db14dd2608f58dd8c
