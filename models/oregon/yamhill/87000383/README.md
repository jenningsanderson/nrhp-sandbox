---
nrhp_ref: '87000383'
nrhp_refs_all:
- '87000383'
name: Londershausen House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 402 Main St.
gers_id: dc3a7c6d-95c8-41d3-a17e-d8337efc027a
status: finished
publishable: true
held_reason: null
lon: -123.07779008
lat: 45.220455900000005
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000383
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000383.py
model_file: models/oregon/yamhill/models-by-gers/dc3a7c6d-95c8-41d3-a17e-d8337efc027a.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07779008
  lat: 45.220455900000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000afffdf7dfac45ec047718e3a3a9c464025fcf785fcc45ec0c0098508389c4640fdf84b8bfac45ec092d90f67349c464087fc3383f8c45ec0ae00f099369c4640afffdf7dfac45ec047718e3a3a9c4640
  bbox:
  - -123.0779128
  - 45.2203492
  - -123.077668
  - 45.220527
  index_anchor_offset_m: 1.97
---

# 87000383 — Londershausen House

402 Main St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `dc3a7c6d-95c8-41d3-a17e-d8337efc027a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000383.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 190m2 rotated square vs 34x36ft (114m2) house; includes porch/adjacent extent, modelled on footprint
- Unseen elevations undocumented

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000383 — Londershausen House (Dayton)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Craftsman Bungalow 1921, rectangular 1.5st (photo 2st front) 34x36ft 3 bays, horizontal tongue-groove siding, gable boxed eaves, shed dormers front/rear (photo diamond window), 4/4 sash grouped threes, entry sidelights, front porch 4 turned columns. Photo front porch/diamond/gable

Model: bespoke `pipeline/manual/87000383.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 190 m2, GERS `dc3a7c6d-95c8-41d3-a17e-d8337efc027a`).
Eave 5.6 m, total 8.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable roof scaled 0.90; footprint/porch extent gap labelled.
Renders: render1,
render2.

Gaps: Footprint 190m2 rotated square vs 34x36ft (114m2) house; includes porch/adjacent extent, modelled on footprint; Unseen elevations undocumented.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87000383.py`; packet `models/oregon/by-gers/dc3a7c6d-95c8-41d3-a17e-d8337efc027a/model.gltf` +
`metadata.json` (77237 bytes, sha256 6bc30a7ee675e4cd…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/87000383.py`: front porch turned columns and wide shed dormer were a slab and a roof hole; added four-column porch and shed dormer mass. Regenerated; render3 viewed (render3). Verdict: Publishable.
