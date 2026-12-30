---
nrhp_ref: '74001723'
nrhp_refs_all:
- '74001723'
name: Old Scotch Church
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: Scotch Church Rd.
gers_id: 14580402-2907-4e85-8c9c-95464c5af44d
status: finished
publishable: true
held_reason: null
lon: -122.99425291052631
lat: 45.57271992105263
eave_height_m: 5.4
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001723.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001723.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001723
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001723.py
model_file: models/oregon/washington/models-by-gers/14580402-2907-4e85-8c9c-95464c5af44d.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.99425291052631
  lat: 45.57271992105263
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000130000005a35bee5a0bf5ec03b2bb35252c94640c059efdca0bf5ec0b832f2c352c94640c4ae9234a4bf5ec017974ffb52c94640ac83cd4aa4bf5ec0b39597fc4fc94640e2cad93ba3bf5ec0139ed0eb4fc94640a63c5f58a3bf5ec09874ef3c4cc946405358a9a0a2bf5ec009ba07324cc946407dd756a2a2bf5ec0bb9289004cc9464060347568a2bf5ec0a4f496bc4bc946402a38bc20a2bf5ec0bb3665b84bc94640609335eaa1bf5ec01b9bc2ef4bc94640361488e8a1bf5ec0f77c282c4cc946408410902fa1bf5ec0d3026a204cc946407edd8e15a1bf5ec09c9b80704fc946400db21b6ca0bf5ec0a2a06f664fc94640c6d4a766a0bf5ec0fbffdda74fc94640ea20544ea0bf5ec0664007a74fc9464084ce1033a0bf5ec0c4b2994352c946405a35bee5a0bf5ec03b2bb35252c94640
  bbox:
  - -122.9944026
  - 45.5726233
  - -122.9941528
  - 45.5728449
  index_anchor_offset_m: 4.02
---

# 74001723 — Old Scotch Church

Scotch Church Rd., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `14580402-2907-4e85-8c9c-95464c5af44d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001723.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001723 — Old Scotch Church, Hillsboro**

Verdict: publishable
Source: SUBSTITUTE source labelled (NPS Photos/Text not digitized or embedded in Text); nomination text/description read where available
Evidence: Carpenter Gothic board-and-batten church,linear nave+S tower,wood buttresses 3 side bays,octagonal gabled belfry+8-sided spire,miniature rose window,rear E ell in footprint; Photos PDF not digitized, substitute photo description labelled
Model: eave 5.4 m, total 15.5 m; GERS 14580402-2907-4e85-8c9c-95464c5af44d; Overture footprint area 325 m2, queue height 12.5, floors None, match score 70.9. Bespoke script pipeline/manual/74001723.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/74001723.py; models/oregon/by-gers/14580402-2907-4e85-8c9c-95464c5af44d/model.gltf; models/oregon/by-gers/14580402-2907-4e85-8c9c-95464c5af44d/metadata.json; render1; render2; 74001723-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and substitute/embedded photos viewed (Photos PDF not digitized, labelled substitute); render2 compared side-by-side.
Largest discrepancy fix: octagonal belfry spire heightened and wood buttresses + miniature rose window added per Sec7 substitute description (Photos not digitized). Regenerated bespoke script (no procedural generator), render3 saved: render3.
