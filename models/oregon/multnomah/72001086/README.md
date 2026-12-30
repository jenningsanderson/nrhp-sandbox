---
nrhp_ref: '72001086'
nrhp_refs_all:
- '72001086'
name: Calvary Presbyterian Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1422 SW 11th Ave.
gers_id: f416516a-9645-4ab7-9176-f05d8852b289
status: finished
publishable: true
held_reason: null
lon: -122.68562799743589
lat: 45.51511138205128
eave_height_m: 6.3
total_height_m: 24.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001086
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/72001086.py
model_file: models/oregon/multnomah/models-by-gers/f416516a-9645-4ab7-9176-f05d8852b289.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68562799743589
  lat: 45.51511138205128
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000270000002d019deee1ab5ec0bddea238ecc1464040e88f1fe0ab5ec01cd36e4febc146405e2f4d11e0ab5ec07c37cc86ebc146401008cfdfdfab5ec09f83786eebc1464076feedb2dfab5ec0b7aba11eecc14640c3256ce4dfab5ec0935ff536ecc1464058ce39d3dfab5ec0163e117aecc1464034ca445bdfab5ec03a5cab3decc14640c487c89fdeab5ec0c7aefe19efc146409a92510adfab5ec0fd93ae4fefc14640b84fd88fdeab5ec06125d52df1c14640f9e24169deab5ec002ef891af1c14640caa65ce1ddab5ec072e6b22cf3c14640d520cceddeab5ec00c63c1b3f3c146409a362dc2deab5ec0124e0b5ef4c1464052cce616dfab5ec09a17714bf5c146402e94a707e0ab5ec053db3cc4f5c1464040a0d8afe0ab5ec029d25856f5c14640288c1cd8e0ab5ec071e07ab9f4c1464021e0b5f0e1ab5ec01d9a6846f5c14640685e6974e2ab5ec0b9da2f44f3c14640d4fd52f5e1ab5ec08afa6e04f3c14640ebe0606fe2ab5ec04fe8f527f1c1464003c46ee9e2ab5ec0c0893265f1c14640b5c766a2e3ab5ec02d32f092eec14640c1ba3b7ce3ab5ec062bb7b80eec146409d8598a6e3ab5ec0458e63daedc14640b50c82d8e3ab5ec02d1e83baedc146401443cdebe3ab5ec02dc25e72edc14640620e27d5e3ab5ec0eca4be2cedc14640200890a1e3ab5ec051b2e611edc146409d407d70e3ab5ec06922c731edc1464062fab9fce2ab5ec0b6bf0ef7ecc146401b344f09e3ab5ec0fe5767c6ecc1464092da7a3ce3ab5ec09f3bc1feebc14640eb22e06be3ab5ec022d85d45ebc14640fdef2d51e2ab5ec0e15e99b7eac14640ce267623e2ab5ec04c851d6bebc146402d019deee1ab5ec0bddea238ecc14640
  bbox:
  - -122.6857862
  - 45.5149755
  - -122.6854175
  - 45.5153127
  index_anchor_offset_m: 3.82
---

# 72001086 — Calvary Presbyterian Church

1422 SW 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f416516a-9645-4ab7-9176-f05d8852b289`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 19.2 below photo spire proportion; spire to 23.5 estimated from photos (labelled), eave/ridge estimated
- Tracery/board-and-batten simplified; porte-cochere (removed, to be replaced per text) omitted

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**72001086 Calvary Presbyterian Church — REVIEW**

Status: **publishable**
Evidence: Cache Text+Photos read/viewed. 1882-83 High Victorian Gothic wood, white board-and-batten, steep dark roofs, SW louvered belfry+spire+pinnacles, buttresses, pointed windows, transept gable.
Iteration: Render1 transept/main roofs too wide, black buttress caps; narrowed roofs, trim caps. Render2 vs W/SW photos: white church, dark spire dominant.
Gaps: Spire height estimated from photo proportion (Overture 19.2 labelled disagreement); tracery simplified; removed porte-cochere omitted.
Script: `pipeline/manual/72001086.py` · Renders: render1/render2

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **publishable**
Evidence: cache Text read, Photos viewed, render2/script/REVIEW/metadata inspected; render3 viewed after fix.
Largest discrepancy: Transept gables blank and belfry louvers rectangular/invisible on render faces; photos: tall pointed transept window, pointed louvered belfry openings, pinnacled spire SW.
Fix (iteration 3): Added tall pointed-arch windows on both transept gable ends and pointed belfry louvers on all 4 tower faces. Render3 viewed: louvers visible under spire, pointed transept window present. Footprint ~75x112ft text OK; spire height estimate labelled stands.
Renders: render1/render2/render3 · Metadata iterations=3, independentReview recorded.
