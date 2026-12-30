---
nrhp_ref: '77001108'
nrhp_refs_all:
- '77001108'
name: Lee, Dr. Norman L., House
state: oregon
county: Lane
county_slug: lane
city: Junction City
address: 655 Holly St.
gers_id: 217f99aa-d405-4c9b-b40b-5730e7bb0d58
status: finished
publishable: true
held_reason: null
lon: -123.20398444444446
lat: 44.2196482
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001108
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/77001108.py
model_file: models/oregon/lane/models-by-gers/217f99aa-d405-4c9b-b40b-5730e7bb0d58.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.20398444444446
  lat: 44.2196482
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000f3aa73b10ecd5ec026fdbd141e1c4640a466b4fa0fcd5ec00283ff081e1c464016acccef0fcd5ec0fe41c9891b1c4640b3b04c640bcd5ec0e62d0db21b1c4640adab5d6e0bcd5ec0c1c1830b1e1c46408268f7f50dcd5ec0a34cb4f51d1c4640eda820f50dcd5ec0af2880bd1d1c4640c92bc6af0ecd5ec0092ccab61d1c4640f3aa73b10ecd5ec026fdbd141e1c4640
  bbox:
  - -123.2041003
  - 44.2195904
  - -123.2038203
  - 44.219668
  index_anchor_offset_m: 3.13
---

# 77001108 — Lee, Dr. Norman L., House

655 Holly St., Junction City, Lane County, Oregon.

Status **finished**. GERS `217f99aa-d405-4c9b-b40b-5730e7bb0d58`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001108.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001108 — Lee, Dr. Norman L., House (Junction City, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1878 2st clapboard house, E gable front with entrance porch and upper balcony, 1st rear kitchen shed in long footprint, double-hung sash, ridge chimney; photos viewed

Model: Overture footprint/GERS `217f99aa-d405-4c9b-b40b-5730e7bb0d58` roots shape/orientation/size; eave 6.0 m, total 9.0 m; model bbox approx 25.1 x 8.9 m plan, 9.0 m high. Packet `models/oregon/by-gers/217f99aa-d405-4c9b-b40b-5730e7bb0d58/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/77001108.py`, render1, render2, `models/oregon/by-gers/217f99aa-d405-4c9b-b40b-5730e7bb0d58/model.gltf`, `models/oregon/by-gers/217f99aa-d405-4c9b-b40b-5730e7bb0d58/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: E entrance porch widened/deepened with balcony retained, frieze band added per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
