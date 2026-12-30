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
lon: -122.68419145333334
lat: 45.5210863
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
anchor:
  lon: -122.68419145333334
  lat: 45.5210863
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000008289e4d0c7ab5ec079605b9ab6c246407e575fb8ceab5ec0fa8e2b3fbac24640bf85d09cd0ab5ec0bcd12236b3c24640849ecdaacfab5ec05d11a1b6b2c24640c2b755b5c9ab5ec0a6e37b90afc24640da2736d5c9ab5ec0ac5e341aafc246409378d4f3c9ab5ec03057f5a8aec24640aba63517c9ab5ec05f515b34aec24640d5e0c7e2c8ab5ec0309fac18aec2464087d052c3c8ab5ec095641d8eaec24640c464051ac7ab5ec0800f5ebbb4c246405fe4afdac6ab5ec0d3dfa69ab4c2464012610d61c6ab5ec0c6fda25fb6c246406a1904b1c7ab5ec008a57911b7c246408289e4d0c7ab5ec079605b9ab6c24640
  bbox:
  - -122.6846077
  - 45.520938
  - -122.6839831
  - 45.5213088
  index_anchor_offset_m: 10.42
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
