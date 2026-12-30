---
nrhp_ref: '95000690'
nrhp_refs_all:
- '95000690'
name: Hill Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2255--2261 Burnside St.
gers_id: f79a181d-03f6-4c9e-8828-6f2b341bf4f4
status: finished
publishable: true
held_reason: null
lon: -122.69761316666667
lat: 45.52363514444445
eave_height_m: 17
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000690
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
source_script: pipeline/manual/95000690.py
model_file: models/oregon/multnomah/models-by-gers/f79a181d-03f6-4c9e-8828-6f2b341bf4f4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69761316666667
  lat: 45.52363514444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000a0658286a3ac5ec078f75b960ac346402e872705a7ac5ec024cbee6e0ac34640d46cd4f9a6ac5ec085c5f2f807c34640ec246c89a6ac5ec0c0817f0008c34640ec246c89a6ac5ec0756671b504c346408d8f60f4a6ac5ec0692e81a504c3464022382ee3a6ac5ec017563bd400c346406564da48a3ac5ec071fd608500c34640a0658286a3ac5ec078f75b960ac34640
  bbox:
  - -122.6976941
  - 45.5234534
  - -122.6974661
  - 45.5237606
  index_anchor_offset_m: 3.43
---

# 95000690 — Hill Hotel

2255--2261 Burnside St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f79a181d-03f6-4c9e-8828-6f2b341bf4f4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000690.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**95000690 — Hill Hotel (Portland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1904 Hill Hotel 5st+basement Georgian/American Renaissance, stucco/brick trapezoidal footprint, S Burnside entrance porch three brick piers arches, regular sash bays, parapet (cornice lost S/E 1959); photos viewed

Model: Overture footprint/GERS `f79a181d-03f6-4c9e-8828-6f2b341bf4f4` roots shape/orientation/size; eave 17 m, total 18.5 m; model bbox approx 18.0 x 36.9 m plan, 17.4 m high. Packet `models/oregon/by-gers/f79a181d-03f6-4c9e-8828-6f2b341bf4f4/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/95000690.py`, render1, render2, `models/oregon/by-gers/f79a181d-03f6-4c9e-8828-6f2b341bf4f4/model.gltf`, `models/oregon/by-gers/f79a181d-03f6-4c9e-8828-6f2b341bf4f4/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: S entrance porch brick piers + arch added (was thin porch slab), 10ft porch depth. Regenerated bespoke script (no procedural generator), render3 saved: render3.
