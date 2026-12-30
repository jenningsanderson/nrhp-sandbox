---
nrhp_ref: '92001331'
nrhp_refs_all:
- '92001331'
name: Wagner Creek School
state: oregon
county: Jackson
county_slug: jackson
city: Talent
address: 8448 Wagner Creek Rd.
gers_id: d7349ea0-f2f3-4e85-a6b7-2b26119210fb
status: finished
publishable: true
held_reason: null
lon: -122.79189613809524
lat: 42.212265847619044
eave_height_m: 4.8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001331
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.6/5, not independently reviewed.'
sculpt: sculpt.py
model_file: models/oregon/jackson/models-by-gers/d7349ea0-f2f3-4e85-a6b7-2b26119210fb.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.79189613809524
  lat: 42.212265847619044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000150000000db55cecacb25ec07854466d2c1b4540dd616e52acb25ec0f95404ee2f1b4540b9c7d287aeb25ec0589fbcd9301b4540836c59beaeb25ec01de967452f1b4540bf709d35aeb25ec0dccbc7ff2e1b4540424fb978aeb25ec024f48eae2d1b45405f341aafafb25ec03cc093162e1b4540e1293f04b0b25ec078f821252c1b454000ea61c3aeb25ec0796eebb82b1b4540129a6e23afb25ec086c6b887291b454023788da7afb25ec068ad0dba291b45406b6c0abfafb25ec00ff27a30291b4540170fef39b0b25ec0621ee857291b45402fc4ea8fb0b25ec0ce082582271b454053758f6caeb25ec06fec7eba261b4540e2d3522faeb25ec0c2887d02281b4540488556ccadb25ec098dbbddc271b45402a6f4738adb25ec0026c9b3d2b1b45407ee36bcfacb25ec0ae3f2e162b1b454048febb99acb25ec0f5a33c4e2c1b45400db55cecacb25ec07854466d2c1b4540
  bbox:
  - -122.7920265
  - 42.2121194
  - -122.7917677
  - 42.2124283
  index_anchor_offset_m: 1.02
---

# 92001331 — Wagner Creek School

8448 Wagner Creek Rd., Talent, Jackson County, Oregon.

Status **finished**. GERS `d7349ea0-f2f3-4e85-a6b7-2b26119210fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Porches/NE addition in polygon, main volume oversize

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.6/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS d7349ea0-f2f3-4e85-a6b7-2b26119210fb (all modelled GERS ['d7349ea0-f2f3-4e85-a6b7-2b26119210fb']) assumptive, old GERS d7349ea0-f2f3-4e85-a6b7-2b26119210fb
Rejection/reassignment/lobe evidence:
- LOBE old d7349ea0 contains exact 8448 Wagner Creek 367m2 articulated porches+NE addition vs 217m2 main
- Same-address fragment and 8394 candidates rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001331.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001331.pdf (cache conflation/oregon-jackson-marion/cache/92001331-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: 90x26ft hipped stucco-concrete gable porches arched portal pilasters classroom bands belfry spire

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=4 features=4 materials=3.5 footprintFit=3 mean=3.6. Footprint-fit >=2.5 required to publish.

### Gaps
- Porches/NE addition in polygon, main volume oversize

Result: finished models/oregon/jackson/models-by-gers/d7349ea0-f2f3-4e85-a6b7-2b26119210fb.gltf bytes=52966 sha256=f5a8bee956e529b9dae40b887dcfbba510b2dabc17e03561822a8a96f2f2d764
