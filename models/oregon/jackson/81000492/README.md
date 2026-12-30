---
nrhp_ref: '81000492'
nrhp_refs_all:
- '81000492'
name: Bybee, Frank E., House
state: oregon
county: Jackson
county_slug: jackson
city: Jacksonville
address: 4491 Jacksonville Hwy.
gers_id: f93f123b-4982-462e-913b-16dbaa83aa6b
status: finished
publishable: true
held_reason: null
lon: -122.9434330736842
lat: 42.32492284736842
eave_height_m: 4.8
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000492.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000492.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000492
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
model_file: models/oregon/jackson/models-by-gers/f93f123b-4982-462e-913b-16dbaa83aa6b.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.9434330736842
  lat: 42.32492284736842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000130000002e04392861bc5ec082fba655992945400fbadffc61bc5ec005c655c098294540fdc11b2d62bc5ec0a076aede97294540982abddb61bc5ec01ee0490b972945405df8664062bc5ec04e08c2ba962945405cb0afd062bc5ec0a781d547962945407496598462bc5ec019b38064952945404b00a37062bc5ec03dd11a28952945404b485ae061bc5ec0c68c4bb0932945406348a9df60bc5ec0a226fa7c9429454099ff46f160bc5ec0ef4d78ae942945401ccaf55b60bc5ec043d6091e952945409fd623c360bc5ec0ef47403b96294540db5031ce5fbc5ec0422cf6f296294540bd4e8f1260bc5ec08301dfc89729454070e591e45ebc5ec09a571a9d9829454070e2f5aa5fbc5ec069e1b20a9b294540334e435461bc5ec0707610e0992945402e04392861bc5ec082fba65599294540
  bbox:
  - -122.9435312
  - 42.3248196
  - -122.9432918
  - 42.325044
  index_anchor_offset_m: 1.99
---

# 81000492 — Bybee, Frank E., House

4491 Jacksonville Hwy., Jacksonville, Jackson County, Oregon.

Status **finished**. GERS `f93f123b-4982-462e-913b-16dbaa83aa6b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is the bespoke hand-built model script, with its Overture footprint inside it. Running it writes the model to `model_file` above.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Polygon oversize vs T+tower ~116m2, assumptive

## Judge / review summary

Re-sculpted 2026-12-28 on the footprint above; same-agent judge mean 3.5/5, not independently reviewed.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

Match: finished GERS f93f123b-4982-462e-913b-16dbaa83aa6b (all modelled GERS ['f93f123b-4982-462e-913b-16dbaa83aa6b']) assumptive, old GERS f93f123b-4982-462e-913b-16dbaa83aa6b
Rejection/reassignment/lobe evidence:
- LOBE old f93f123b named Frank E. Bybee House contains 4491 W Main 229m2 articulated T+tower
- Unaddressed neighbour e46df03b rejected

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000492.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000492.pdf (cache conflation/oregon-jackson-marion/cache/81000492-*.pdf; Section 7 text read, photo pages viewed 2026-12-28)
Evidence: T-plan 1.5st arm16x36+stem12x24 steep gables dormers hip porch white clapboard 18x18ft water tower

### Iterations
- render1 initial bespoke re-sculpt rooted in latest-Overture footprint/lobe, from text/photos
- render2 JUDGE same-agent: largest discrepancy fixed (azimuth/front, tower/pavilion/belvedere/monitor/chimney/porch-edge fixes where applicable, see script JUDGE r1 comments)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth 2/2 — NOT independent review)
Scores /5: massingRoof=3.5 openingsBays=3.5 features=4 materials=3.5 footprintFit=3 mean=3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Polygon oversize vs T+tower ~116m2, assumptive

Result: finished models/oregon/jackson/models-by-gers/f93f123b-4982-462e-913b-16dbaa83aa6b.gltf bytes=58456 sha256=981930e765bc9024fc4d39c23801058911b1d980328da3d0c3b4b2266dc279d5
