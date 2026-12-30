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
lon: -123.0354524
lat: 44.9387041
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
