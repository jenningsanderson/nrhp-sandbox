---
nrhp_ref: '74002294'
nrhp_refs_all:
- '74002294'
name: First Presbyterian Church of Portland
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1200 SW Alder
gers_id: f9ce0e32-372b-4d60-a36c-dd9b5d80090c
status: finished
publishable: true
held_reason: null
lon: -122.6843185
lat: 45.5211154
eave_height_m: 11.3
total_height_m: 56.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002294
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint bbox 48.7x41m rotated -21deg area 1070m2 vs text 85x140ft=1106m2: good'
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74002294.py
model_file: models/oregon/multnomah/models-by-gers/f9ce0e32-372b-4d60-a36c-dd9b5d80090c.gltf
index: models/oregon/multnomah/index.yaml
---

# 74002294 — First Presbyterian Church of Portland

1200 SW Alder, Portland, Multnomah County, Oregon.

Status **finished**. GERS `f9ce0e32-372b-4d60-a36c-dd9b5d80090c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74002294.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint bbox 48.7x41m rotated -21deg area 1070m2 vs text 85x140ft=1106m2: good

## Gaps

- Overture height 15.8m is roof-ish; spire modelled to text 185ft
- Rustication/tracery simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74002294 First Presbyterian Church of Portland — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/74002294-Text.pdf` / `74002294-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/74002294.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `f9ce0e32-372b-4d60-a36c-dd9b5d80090c`. No generic generator, no photo textures.

View compared: SE/NE spire view. Matched: basalt Gothic, 185ft NE spire, steep auditorium, narthex, rose dormers, porte-cochere.

### Iteration 1 -> 2
render1 matched photo massing; retained (iteration 2 re-render verified). Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
rustication/tracery simplified. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/f9ce0e32-372b-4d60-a36c-dd9b5d80090c/metadata.json` (iterations=2).

### Independent review (render3) — publishable
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: spire same near-black as slate roof (text: copper sheathing 1929); great south arched window undersized. Fixed: copper-green spire material, south window 2.6->3.6m wide/taller. Render3 viewed vs south-east photo (185ft spire, steep auditorium, rose dormers). Remaining: rustication/tracery simplified.
Metadata iterations=3, renders render1-3.
