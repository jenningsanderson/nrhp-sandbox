---
nrhp_ref: '80003333'
nrhp_refs_all:
- '80003333'
name: First Congregational Church
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 492 E. 13th Ave.
gers_id: 096fd26b-b855-426d-a1d1-1b47e11c5b7d
status: finished
publishable: true
held_reason: null
lon: -123.08560217575757
lat: 44.045169563636364
eave_height_m: 9
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003333
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003333.py
model_file: models/oregon/lane/models-by-gers/096fd26b-b855-426d-a1d1-1b47e11c5b7d.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08560217575757
  lat: 44.045169563636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000021000000d3d5c2d17ac55ec0dd17e137cf0546408b51d7da7bc55ec049580a37cf0546402c3295d97bc55ec0fc4a3151ce054640a393a5d67bc55ec040941e3cc9054640a393a5d67bc55ec0708e84c7c80546400ed4ced57bc55ec03ad7e6b5c80546407914f8d47bc55ec041a08e22c6054640323a20097bc55ec0d65f6523c605464009a469f57ac55ec0d65f6523c605464009a469f57ac55ec0be4ba94bc60546409d6340f67ac55ec0e7960cb6c70546409d6340f67ac55ec0db8c2ecac705464010255af278c55ec09acbb2ccc70546403f92edd778c55ec09acbb2ccc70546403f92edd778c55ec0cf543ebac70546403f92edd778c55ec0ffd8dab1c7054640e072abd678c55ec09542c5ddc5054640f2c693ee78c55ec09542c5ddc505464068dab4087bc55ec0d60341dbc5054640f18fad1d7bc55ec0d60341dbc5054640f18fad1d7bc55ec01e6e8786c5054640c7832d767bc55ec01e6e8786c50546409156c6d07bc55ec0a76b370bc5054640e45421d47bc55ec0961aeb2cc4054640147d99837bc55ec013e0aaa1c3054640d331e7197bc55ec0a89f81a2c305464008d27b197bc55ec0074c9649c3054640f9eb5fa376c55ec01989754fc305464040c9d3a876c55ec062026d61cc054640629346167ac55ec07a443b5dcc05464086240e347ac55ec07a443b5dcc054640446392367ac55ec007978e39cf054640d3d5c2d17ac55ec0dd17e137cf054640
  bbox:
  - -123.0856845
  - 44.0450222
  - -123.0853661
  - 44.0453865
  index_anchor_offset_m: 10.94
---

# 80003333 — First Congregational Church

492 E. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `096fd26b-b855-426d-a1d1-1b47e11c5b7d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003333.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003333 — First Congregational Church (Eugene, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: First Congregational modified-H plan, gunite/stucco, sanctuary W leg 4/12 gable cavetto cornice, classroom E leg, N entry pent roof brackets, large segmental-arch window above, tall narrow side windows, courtyard notch in footprint; photos viewed

Model: Overture footprint/GERS `096fd26b-b855-426d-a1d1-1b47e11c5b7d` roots shape/orientation/size; eave 9 m, total 12 m; model bbox approx 25.9 x 43.5 m plan, 13.3 m high. Packet `models/oregon/by-gers/096fd26b-b855-426d-a1d1-1b47e11c5b7d/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/80003333.py`, render1, render2, `models/oregon/by-gers/096fd26b-b855-426d-a1d1-1b47e11c5b7d/model.gltf`, `models/oregon/by-gers/096fd26b-b855-426d-a1d1-1b47e11c5b7d/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: large segmental-arch sanctuary window + pent-roof entry porch widened per N photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
