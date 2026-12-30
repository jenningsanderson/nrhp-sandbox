---
nrhp_ref: '91000054'
nrhp_refs_all:
- '91000054'
name: Flavel, George C. and Winona, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 818 Grand Ave.
gers_id: f53e6dfd-3350-4cd5-859c-a6affcf3c6a9
status: finished
publishable: true
held_reason: null
lon: -123.83459358
lat: 46.1865476
eave_height_m: 5.5
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000054
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000054.py
model_file: models/oregon/clatsop/models-by-gers/f53e6dfd-3350-4cd5-859c-a6affcf3c6a9.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83459358
  lat: 46.1865476
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a77a32ff68f55ec0b6ca02dce2174740abd271906bf55ec0b09701c2e217474046802e756bf55ec047df49b0dd1747404128efe368f55ec0e2d121cbdd174740a77a32ff68f55ec0b6ca02dce2174740
  bbox:
  - -123.8346902
  - 46.1864529
  - -123.834527
  - 46.1866107
  index_anchor_offset_m: 2.09
---

# 91000054 — Flavel, George C. and Winona, House

818 Grand Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `f53e6dfd-3350-4cd5-859c-a6affcf3c6a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000054.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000054 — Flavel, George C. and Winona, House (Astoria, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1879 1.5st vernacular Gothic frame house, N-S plan, main gable, wraparound porch two sides turned posts/jigsaw braces, rear 1st kitchen addition flat roof in footprint, corbelled brick chimney; photos viewed

Model: Overture footprint/GERS `f53e6dfd-3350-4cd5-859c-a6affcf3c6a9` roots shape/orientation/size; eave 5.5 m, total 9 m; model bbox approx 12.9 x 19.6 m plan, 9.8 m high. Packet `models/oregon/by-gers/f53e6dfd-3350-4cd5-859c-a6affcf3c6a9/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/91000054.py`, render1, render2, `models/oregon/by-gers/f53e6dfd-3350-4cd5-859c-a6affcf3c6a9/model.gltf`, `models/oregon/by-gers/f53e6dfd-3350-4cd5-859c-a6affcf3c6a9/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: wraparound porch deepened/widened, gable steepened (TOTAL 9->9.8). Regenerated bespoke script (no procedural generator), render3 saved: render3.
