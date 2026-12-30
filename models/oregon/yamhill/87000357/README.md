---
nrhp_ref: '87000357'
nrhp_refs_all:
- '87000357'
name: Free Methodist Church
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 411 Oak St.
gers_id: 3ab563d9-cf8b-4802-bc78-b26239c5c939
status: finished
publishable: true
held_reason: null
lon: -123.08033660000001
lat: 45.222083
eave_height_m: 4.5
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000357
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
source_script: pipeline/manual/87000357.py
model_file: models/oregon/yamhill/models-by-gers/3ab563d9-cf8b-4802-bc78-b26239c5c939.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08033660000001
  lat: 45.222083
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000005000000f374ae2825c55ec0973b33c1709c4640c3bcc79926c55ec0c7f319506f9c464012dc48d922c55ec0d7a546e8679c464042942f6821c55ec0a6ed5f59699c4640f374ae2825c55ec0973b33c1709c4640
  bbox:
  - -123.080481
  - 45.221921
  - -123.080164
  - 45.222191
  index_anchor_offset_m: 3.18
---

# 87000357 — Free Methodist Church

411 Oak St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `3ab563d9-cf8b-4802-bc78-b26239c5c939`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000357.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000357 — Free Methodist Church (Dayton, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1885 1st Free Methodist Church, rectangular 3 bays deep, horizontal siding, steep gable boxed eaves, round-arch 1/1 sash cap moldings, altered front entry, rear parsonage addition in long footprint; photo viewed

Model: Overture footprint/GERS `3ab563d9-cf8b-4802-bc78-b26239c5c939` roots shape/orientation/size; eave 4.5 m, total 8 m; model bbox approx 25.3 x 30.4 m plan, 8.0 m high. Packet `models/oregon/by-gers/3ab563d9-cf8b-4802-bc78-b26239c5c939/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/87000357.py`, render1, render2, `models/oregon/by-gers/3ab563d9-cf8b-4802-bc78-b26239c5c939/model.gltf`, `models/oregon/by-gers/3ab563d9-cf8b-4802-bc78-b26239c5c939/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: front entry porch widened, round-arch front window added, gable steepened (TOTAL 8->8.6). Regenerated bespoke script (no procedural generator), render3 saved: render3.
