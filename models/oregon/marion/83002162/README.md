---
nrhp_ref: '83002162'
nrhp_refs_all:
- '83002162'
name: First Methodist Episcopal Church of Salem
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 600 State St.
gers_id: ed3f4f4b-5691-42a3-8d41-9284e433eb9a
status: finished
publishable: true
held_reason: null
lon: -123.03538734722221
lat: 44.93875640277778
eave_height_m: 10.8
total_height_m: 56.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002162
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 50.4x60.2m area 1538m2 is merged complex (church alone ~20x32.6m); NRHP
    point 7m from footprint, exact address+name evidence; not held - wings are documented parts
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002162.py
model_file: models/oregon/marion/models-by-gers/ed3f4f4b-5691-42a3-8d41-9284e433eb9a.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03538734722221
  lat: 44.93875640277778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000240000004c0059e347c25ec0e2fb8799227846409255b6b43fc25ec02082058b1e7846406ffbd4673dc25ec0b01d8cd8277846405d4590943ec25ec02d53dd6d28784640aaf9e06b3ec25ec08c417111297846406302c81a3fc25ec00316af6829784640216f5e413fc25ec0dfe3a7cc28784640df1d746440c25ec04adc195c297846402c87719241c25ec04dc0af91247846406c87d05243c25ec0c951256f2578464002a667d542c25ec045532c6d27784640aed51ef642c25ec0518b1c7d277846407305251642c25ec00843780f2b784640ae1dd66542c25ec05b6fe5362b784640a213f87942c25ec09082a7902b784640cc1f782142c25ec0e951a7f22c7846403e096cce41c25ec0d7e6b5c82c7846406715ec7541c25ec09bf6de292e78464031c8a71144c25ec0948f93782f784640665133ff43c25ec029ab8ec12f784640c50e194545c25ec0f3d94b6430784640421658b645c25ec06bfc789e2e784640a782401d45c25ec083e222522e7846405f18fa7145c25ec0a28b3cff2c78464042ff4ea445c25ec025e021d62c784640fa9408f945c25ec0a28b3cff2c7846406b1ca0ea46c25ec0cd02ed0e297846404746bd9646c25ec0e516a9e628784640e80f728346c25ec0b636e8a628784640e294b9f946c25ec0fea666c526784640f4a386db46c25ec01cee23b7267846405f40d42247c25ec0f3fee49425784640c492173e47c25ec040f850a2257846409481a8a047c25ec082bf0413247846404d8d2b8947c25ec05f454607247846404c0059e347c25ec0e2fb879922784640
  bbox:
  - -123.0356377
  - 44.9384321
  - -123.0349979
  - 44.9389768
  index_anchor_offset_m: 7.73
---

# 83002162 — First Methodist Episcopal Church of Salem

600 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `ed3f4f4b-5691-42a3-8d41-9284e433eb9a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002162.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 50.4x60.2m area 1538m2 is merged complex (church alone ~20x32.6m); NRHP point 7m from footprint, exact address+name evidence; not held - wings are documented parts

## Gaps

- Complex footprint merges church+temple+education addition; all composed inside envelope, junctions simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002162 First Methodist Episcopal Church of Salem — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/83002162-Text.pdf` / `83002162-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/83002162.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `ed3f4f4b-5691-42a3-8d41-9284e433eb9a`. No generic generator, no photo textures.

View compared: north/west facades, spire. Matched: brick Gothic, wheel window, transepts, NW belfry+185ft spire, rear temple/east wings.

### Iteration 1 -> 2
wing flat-roof fan -> slab, wheel window enlarged. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
merged complex footprint; wings documented parts. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/ed3f4f4b-5691-42a3-8d41-9284e433eb9a/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: wheel window was square purple panel; azimuth hid north facade. Fixed: true round wheel-window disc (r=2.15m) with cross mullions, AZ 150->175 (north facade, triple doors, NW spire). Render3 viewed vs engraving north/west facades. Remaining: merged complex footprint (church+temple+education, documented wings composed in envelope); junctions simplified. Not held.
Metadata iterations=3, renders render1-3.
