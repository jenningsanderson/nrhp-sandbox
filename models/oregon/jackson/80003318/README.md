---
nrhp_ref: '80003318'
nrhp_refs_all:
- '80003318'
name: Eddings-Provost House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 364 Vista St.
gers_id: 0a9db3f9-dae5-43cb-840f-34bbc4d85732
status: finished
publishable: true
held_reason: null
lon: -122.71112463846154
lat: 42.19297146153846
eave_height_m: 6.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003318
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
model_file: models/oregon/jackson/models-by-gers/0a9db3f9-dae5-43cb-840f-34bbc4d85732.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71112463846154
  lat: 42.19297146153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000d0000007c2c7de882ad5ec07cbaba63b118454035272f3281ad5ec034f44f70b118454047640e3881ad5ec069d3c732b31845408e27ddf181ad5ec05796e82cb31845408822eefb81ad5ec03eec8502b6184540e621533e84ad5ec00835e8f0b5184540fe63213a84ad5ec0a98e0bbdb418454057f1a19f84ad5ec05690b0b9b41845407b54579984ad5ec0b6700ff8b218454010bba58b83ad5ec0f22c9cffb21845401cdc8c8983ad5ec0a57be761b2184540998a43ec82ad5ec08d391966b21845407c2c7de882ad5ec07cbaba63b1184540
  bbox:
  - -122.7112197
  - 42.1929135
  - -122.7110105
  - 42.1930545
  index_anchor_offset_m: 1.86
---

# 80003318 — Eddings-Provost House

364 Vista St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `0a9db3f9-dae5-43cb-840f-34bbc4d85732`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Polygon oversize merges veranda/rear mass

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.4/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS 0a9db3f9-dae5-43cb-840f-34bbc4d85732 (all modelled GERS ['0a9db3f9-dae5-43cb-840f-34bbc4d85732']) assumptive, old GERS e28b832c-195c-4e74-b04d-c49ccc66b238
Rejection/reassignment/lobe evidence:
- REASSIGNED 0a9db3f9 contains exact 364 Vista 182m2 articulated vs 107m2+bay/veranda
- Old e28b832c 45m2 at 364-1/2 fragment rejected; 385 Pearl rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003318.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003318.pdf (cache conflation/oregon-jackson-marion/cache/80003318-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: Queen Anne/Eastlake 36x32ft west polygonal bay steep gables wraparound veranda stone foundation

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=3.5 materials=3.5 footprintFit=3 mean=3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Polygon oversize merges veranda/rear mass

Result: finished models/oregon/jackson/models-by-gers/0a9db3f9-dae5-43cb-840f-34bbc4d85732.gltf bytes=106109 sha256=c5f3012ca74d79367814eeb14796ff9121818ea5ab508dd7ad4bfd0a06329d40
