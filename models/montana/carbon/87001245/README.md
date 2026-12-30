---
nrhp_ref: '87001245'
nrhp_refs_all:
- '87001245'
name: Nutting Rental
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: Carbon Ave.
gers_id: e4c8f929-c42a-404d-875f-68314cf1f7f4
status: finished
publishable: true
held_reason: null
lon: -108.91602162857143
lat: 45.2940856
eave_height_m: 3.25
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001245
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict publishable in judge_summary; sculpting package verdict UNJUDGED (no JUDGE.md, no rubric scores). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint L-shape 15.6x9.1m/117m2 fits main+west ell+porch notch vs 752sqft+porches
    documented.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001245.py
model_file: models/montana/carbon/models-by-gers/e4c8f929-c42a-404d-875f-68314cf1f7f4.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91602162857143
  lat: 45.2940856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000e374ed66a13a5bc0a578a6e1a5a5464048991e5ea13a5bc0be501b30a3a5464078962023a03a5bc0fa0ca837a3a5464037d5a425a03a5bc059294effa3a54640383a9d1a9e3a5bc0a622ba0ca4a5464014d7e7209e3a5bc02e2e9ff6a5a54640e374ed66a13a5bc0a578a6e1a5a54640
  bbox:
  - -108.9161012
  - 45.2940426
  - -108.9158999
  - 45.2941273
  index_anchor_offset_m: 9.96
---

# 87001245 — Nutting Rental

Carbon Ave., Bridger, Carbon County, Montana.

Status **finished**. GERS `e4c8f929-c42a-404d-875f-68314cf1f7f4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001245.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint L-shape 15.6x9.1m/117m2 fits main+west ell+porch notch vs 752sqft+porches documented.

## Gaps

- Main roof read as hip from single photo vs text 'gable roof' - labelled inference (cross-gable removed in indep review); stained door lights simplified; enclosed west porch as window row only

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001245 Nutting Rental — manual review (Tier B tranche 1/5)**

Verdict: **publishable**
GERS: e4c8f929-c42a-404d-875f-68314cf1f7f4 · Bridger, Carbon County · Carbon Ave.
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/87001245-Text.pdf` / `87001245-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: looking northwest photo #8.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001245.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001245.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/87001245
Script: `pipeline/manual/87001245.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/e4c8f929-c42a-404d-875f-68314cf1f7f4/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: small gable duplex + gable ell west, south porch turned posts serving both doors, 8-panel doors, two interior brick chimneys, 1/1 sash, triple tall SE corner windows, bracketed hood south pair, novelty siding, enclosed west side porch, stone foundation
- Photo viewed looking NW: low house, front porch with lattice frieze, triple corner windows, two chimneys

Footprint fit: Footprint L-shape 15.6x9.1m/117m2 fits main+west ell+porch notch vs 752sqft+porches documented.
Match: tier B, distance 2.3m, area 117m2, evidence ['2.3m from footprint', 'road match west carbon avenue'].

Iterations (2; independent reviewer to add 3rd):
Render1: viewpoint NE rear, porch/corner windows hidden. Render2: AZ to front/south + gable fix; porch notch, duplex doors, SE triple corner windows, chimneys read vs photo.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Main roof read as hip+cross-gable from single photo vs text 'gable roof' - labelled inference; stained door lights simplified

### Independent review (render3) — publishable (unchanged)
Cache text read; 2 photo pages + render2 viewed. Largest: porch flat floating slab/no deck; chimneys wall-cream oversize; spurious cross-gable mass; hooded pair on wrong (main) south wall. Fixed: sloped porch roof, raised deck, turned posts with collars, lattice frieze slats, slim capped brick chimneys, hip main roof without cross-gable, hooded pair moved to west-ell south wall with brackets, AZ to S/SE. Render3 viewed vs looking-NW photo: porch, triple SE corner windows, hooded pair, chimneys read. Remaining: hip roof vs text 'gable roof' labelled inference; stained door lights simplified. L footprint fits duplex+ell+porch notch - publishable.
