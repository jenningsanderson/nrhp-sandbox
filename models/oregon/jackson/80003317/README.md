---
nrhp_ref: '80003317'
nrhp_refs_all:
- '80003317'
name: Coolidge, Orlando, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 137 N. Main St.
gers_id: 7b301a73-9a33-49d1-b1a8-c3d78e9c6302
status: finished
publishable: true
held_reason: null
lon: -122.71739352
lat: 42.199540559999996
eave_height_m: 5.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003317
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
source_script: pipeline/manual/80003317.py
model_file: models/oregon/jackson/models-by-gers/7b301a73-9a33-49d1-b1a8-c3d78e9c6302.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71739352
  lat: 42.199540559999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ad6818e3e8ad5ec0a0e3fe7e8c1945408dfee1f8ebad5ec0b973bc5d8a194540dbccd71bebad5ec0f092ee9d8719454030d7a205e8ad5ec06cc207c089194540ad6818e3e8ad5ec0a0e3fe7e8c194540
  bbox:
  - -122.7175276
  - 42.1994512
  - -122.7172865
  - 42.1996001
  index_anchor_offset_m: 1.99
---

# 80003317 — Coolidge, Orlando, House

137 N. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `7b301a73-9a33-49d1-b1a8-c3d78e9c6302`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003317.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003317 — Coolidge, Orlando, House (Ashland, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: c1875 1.5st L Italianate, lap siding, bracketed cornice, three gables, E front door, 1929 bungalow porch with deck above, N/S bay windows, two brick chimneys; photos viewed

Model: Overture footprint/GERS `7b301a73-9a33-49d1-b1a8-c3d78e9c6302` roots shape/orientation/size; eave 5.0 m, total 8.5 m; model bbox approx 21.5 x 17.0 m plan, 8.5 m high. Packet `models/oregon/by-gers/7b301a73-9a33-49d1-b1a8-c3d78e9c6302/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/80003317.py`, render1, render2, `models/oregon/by-gers/7b301a73-9a33-49d1-b1a8-c3d78e9c6302/model.gltf`, `models/oregon/by-gers/7b301a73-9a33-49d1-b1a8-c3d78e9c6302/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: steepened gables (TOTAL 8.5->9.8), bungalow porch widened, bay enlarged per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
