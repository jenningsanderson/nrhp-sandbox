---
nrhp_ref: '12001092'
nrhp_refs_all:
- '12001092'
name: Grand Ronde Rail Depot
state: oregon
county: Polk
county_slug: polk
city: Grand Ronde
address: 8615 Grand Ronde Rd.
gers_id: 78872f56-f5b2-4dce-9e07-384f3f9ac0df
status: finished
publishable: true
held_reason: null
lon: -123.61076358
lat: 45.06001006
eave_height_m: 6.1
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001092
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 17.7x9.1m/163m2 larger than 52x20ft building; canopy/platform included,
    masses inset
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12001092.py
model_file: models/oregon/polk/models-by-gers/78872f56-f5b2-4dce-9e07-384f3f9ac0df.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.61076358
  lat: 45.06001006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000776a2e3718e75ec05405fe4bad8746400762348614e75ec048fb1f60ad874640431ec18d14e75ec0ed612f14b0874640e8c64f3e18e75ec0f96b0d00b0874640776a2e3718e75ec05405fe4bad874640
  bbox:
  - -123.6108547
  - 45.0599761
  - -123.6106277
  - 45.060061
  index_anchor_offset_m: 1.99
---

# 12001092 — Grand Ronde Rail Depot

8615 Grand Ronde Rd., Grand Ronde, Polk County, Oregon.

Status **finished**. GERS `78872f56-f5b2-4dce-9e07-384f3f9ac0df`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12001092.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 17.7x9.1m/163m2 larger than 52x20ft building; canopy/platform included, masses inset

## Gaps

- Knee braces as posts; platform not modeled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12001092 Grand Ronde Rail Depot (Grand Ronde) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/12001092.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/78872f56-f5b2-4dce-9e07-384f3f9ac0df/` (metadata.json + model.gltf, 506 tris, 78246 bytes).
Status: **publishable**

View compared: S facade vs 1960/2012 photos.

### Iteration 1 -> 2
Photos in Text PDF (Photos URL placeholder). Render1 roof overhang/canopy oversize; iter2 reduced overhang, east canopy/windows. Bay+canopy+W wing retained.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: 2-story primary + 1.5-story W wing, Craftsman deep eaves/brackets, gable+intersecting S gable, hip canopy S/E/N, 2-story S bay, 6/1 windows
- Photos viewed (in Text PDF; Photos URL placeholder): S facade bay/canopy, N facade, eave brackets, blue-grey siding
- Gap: Knee braces as posts; platform not modeled
- Footprint: Footprint 17.7x9.1m/163m2 larger than 52x20ft building; canopy/platform included, masses inset

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/12001092.py`, reran with argument `3`.
Status: **publishable**
Packet after iter3: `models/oregon/by-gers/78872f56-f5b2-4dce-9e07-384f3f9ac0df/` (582 tris, 89188 bytes, metadata iterations=3).
Fixes: Viewpoint AZ45->18 to match south+east photo 5; canopy posts S+E, pent roof over bay first floor, bay corner boards, eave knee-brace hints; main entry door west of bay (text: three south doors, two on west wing).
Remaining: Knee braces are posts/blocks, not sawn brackets; platform not modeled; canopy overhangs footprint N/E edges (footprint includes canopy/platform, masses inset).
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
