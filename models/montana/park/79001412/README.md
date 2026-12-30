---
nrhp_ref: '79001412'
nrhp_refs_all:
- '79001412'
name: Ebert Ranch
state: montana
county: Park
county_slug: park
city: Livingston
address: U.S. 89
gers_id: 6acdf9ba-25fc-4691-899c-2961e915624c
status: finished
publishable: true
held_reason: null
lon: -110.52053000000001
lat: 45.7007164
eave_height_m: 3.7
total_height_m: 7.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001412
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'Footprint 19.8 x 10.1m (199 m2) vs nomination plan 32x56 ft (9.75x17.07m, 166 m2):
    ML outline likely includes porch/bay. Front width 10.1m matches 32ft. Acceptable, flagged.'
  gaps_count: 4
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79001412.py
model_file: models/montana/park/models-by-gers/6acdf9ba-25fc-4691-899c-2961e915624c.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.52053000000001
  lat: 45.7007164
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000dfb3db14ea15bc00b7bdae1afd946400dfb3db14ea15bc01c7e37ddb2d946405325cade52a15bc01c7e37ddb2d946405325cade52a15bc00b7bdae1afd946400dfb3db14ea15bc00b7bdae1afd94640
  bbox:
  - -110.520683
  - 45.70068
  - -110.520428
  - 45.700771
  index_anchor_offset_m: 13.85
---

# 79001412 — Ebert Ranch

U.S. 89, Livingston, Park County, Montana.

Status **finished**. GERS `6acdf9ba-25fc-4691-899c-2961e915624c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001412.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 19.8 x 10.1m (199 m2) vs nomination plan 32x56 ft (9.75x17.07m, 166 m2): ML outline likely includes porch/bay. Front width 10.1m matches 32ft. Acceptable, flagged.

## Gaps

- Garage behind house (hip roof, sheet-metal cupola, weathervane) excluded - separate building
- Ashlar coursing/red mortar, porch mansard shingle detail not modeled
- Dormer placement inferred (text: three dormers; photo shows front gable + tower)
- Sandstone/shingle colours estimated (B/W photo; text: local sandstone)

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79001412 Ebert Ranch - manual review**

Sources actually read/viewed: Text p.62; Photos p.1 front elevation looking west.
Nomination Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001412.pdf
Nomination Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001412.pdf
Script: pipeline/manual/79001412.py (bespoke; _batch2_builder footprint-rooted)
Renders: render1, render2 ()

### Render vs photo iteration
Render1 (az35): front/tower barely visible, rear screen porch near-white box. Render2 (az60, photo viewpoint): octagonal SE bay + tent roof left, front porch 4 posts, front cross-gable + attic window, hip roof, dormers, 3 chimneys match photo. Screen porch recoloured stone/tan.

Remaining gaps/mismatch: see bestModel.gaps and bestModel.footprintMismatch in
models/montana/by-gers/<gers>/metadata.json. Colours estimated where photos are
B/W and text is silent. No photo textures, no generic generator.

### Independent review (render3) — FIXED/PASS

Render2 cross-gable/bay/dormers/chimneys were centred on y=0 but footprint y[-4.02,6.04] (front centre y=1.01); octagonal bay R1.95 centred on the corner protruded ~2m and was all-stone. Recentred cross-gable (pale shingled, Photo p.1), bay R1.6 at SE corner with stone base + shingled upper octagon + steep tent/finial, dormers/chimneys shifted to real walls/ridge, panel openings. Render3 (az60) vs Photo p.1: tower left, porch, front gable+attic window match.
Renders: render3 added; metadata iterations/renders/bytes updated by rerun.
