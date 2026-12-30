---
nrhp_ref: '80003321'
nrhp_refs_all:
- '80003321'
name: Central Point Public School
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 450 S. 4th St.
gers_id: e0a8891a-5382-43ca-a207-8c28b15d7396
status: held
publishable: false
held_reason: Footprint is whole merged school campus (6506m2) vs historic block 551m2; modelled historic
  block only, placement inferred, needs rematch
lon: -122.9124552
lat: 42.371718
eave_height_m: 10.6
total_height_m: 20.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003321
quality:
  verdict: held
  held_reason: Footprint is whole merged school campus (6506m2) vs historic block 551m2; modelled historic
    block only, placement inferred, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 6506, ''textBlockAreaM2'': 551, ''note'': ''campus polygon
    includes 1925 high school, Camp White cottages and later buildings per nomination text''}'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003321.py
model_file: models/oregon/jackson/models-by-gers/e0a8891a-5382-43ca-a207-8c28b15d7396.gltf
index: models/oregon/jackson/index.yaml
---

# 80003321 — Central Point Public School

450 S. 4th St., Central Point, Jackson County, Oregon.

Status **held** — held: Footprint is whole merged school campus (6506m2) vs historic block 551m2; modelled historic block only, placement inferred, needs rematch. GERS `e0a8891a-5382-43ca-a207-8c28b15d7396`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003321.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintAreaM2': 6506, 'textBlockAreaM2': 551, 'note': 'campus polygon includes 1925 high school, Camp White cottages and later buildings per nomination text'}

## Gaps

- HELD: queue footprint 6506m2/112x130m is the whole merged campus (1925 high school + cottages + later buildings), not the 551m2 historic block; block modelled at text dims on street-grid orientation in northern complex, placement inferred - needs rematch
- Tower/chimney heights from photo proportions; fire escapes in photos omitted
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003321 Central Point Public School — REVIEW**

Status: **held** (footprint wrong; model itself sculpted to text/photos)

Evidence: Nomination Text Item 7 read and Photos viewed from cache
(north/front, south, east, west, bell-tower detail): simplified American
Renaissance three-story brick school, 90x66 ft on a high concrete basement,
hip slate roof, wide eave/frieze, wooden pyramidal-roofed bell tower above
the north eaves with louvered openings, corner turrets and finial, two brick
chimneys, banks of five tall windows, segmental individual windows, small
basement windows, semicircular-arched central portal with concrete name
panel, east concrete storage unit.

Iteration (render1 -> render2, vs photos): Render1 viewed the rear with the
tower hidden and a white eave-band top cap showing through the hip roof;
tower was squat versus the detail photo. Re-rendered from the front/side,
converted the eave band to open segmented quads, and raised the tower stages,
pyramid roof and finial. Render2 matches the brick block, banked windows,
white basement and prominent front tower in the north/front photo.

Gaps/held: **Held.** Queue footprint (6506 m2, 112x130 m) is the whole merged
school campus — 1925 high school, Camp White cottages and later buildings —
not the 551 m2 historic block. Block modelled at text dimensions on the
street-grid orientation in the northern complex; placement is inferred.
Needs rematch to a historic-block footprint before publish.

Script: `pipeline/manual/80003321.py` · Renders: render1, render2

### Independent review (render3) — held
Reviewer did not sculpt. Cache nomination Text read + Photos pages rendered/viewed + render2 viewed. Largest: render2 symmetric banks of five both sides of portal vs Text north elevation (two segmental windows left, bank of five right) and photos #1/#8, rear #2 same physical sides; storage unit protruded 6.4m as a wedge vs low ~3m unit in east photo #3. Fixed asymmetry front/rear and storage; render3 viewed vs front/east photos. **Held preserved** — whole-campus footprint, placement inferred. Remaining: side counts simplified, fire escapes omitted.
Metadata iterations=3, renders render1-3.
