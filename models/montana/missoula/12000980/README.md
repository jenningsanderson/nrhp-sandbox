---
nrhp_ref: '12000980'
nrhp_refs_all:
- '12000980'
name: Ressler, Guy, Homestead House
state: montana
county: Missoula
county_slug: missoula
city: Huson
address: Near Burnt Fork Cr.
gers_id: f248d1ee-be9e-4726-b7a7-22e8f85f118f
status: finished
publishable: true
held_reason: null
lon: -114.6262192
lat: 47.2192834
eave_height_m: 2.55
total_height_m: 5.3999999999999995
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000980
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'Footprint 9.7 x 6.2m (60 m2, ML) vs nomination 24.5 x 18 ft (7.47 x 5.49m, 41 m2):
    ML outline likely includes roof/purlin overhang. Form rooted in footprint; plan ~30% long - flagged,
    not rescaled silently.'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000980.py
model_file: models/montana/missoula/models-by-gers/f248d1ee-be9e-4726-b7a7-22e8f85f118f.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.6262192
  lat: 47.2192834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000e388b5f814a85cc05c55f65d119c47407ff78e1a13a85cc0fe800706109c474008c72c7b12a85cc0b0af75a9119c47406d58535914a85cc03e0801f9129c4740e388b5f814a85cc05c55f65d119c4740
  bbox:
  - -114.62628
  - 47.219239
  - -114.626128
  - 47.219329
  index_anchor_offset_m: 17.91
---

# 12000980 — Ressler, Guy, Homestead House

Near Burnt Fork Cr., Huson, Missoula County, Montana.

Status **finished**. GERS `f248d1ee-be9e-4726-b7a7-22e8f85f118f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000980.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 9.7 x 6.2m (60 m2, ML) vs nomination 24.5 x 18 ft (7.47 x 5.49m, 41 m2): ML outline likely includes roof/purlin overhang. Form rooted in footprint; plan ~30% long - flagged, not rescaled silently.

## Gaps

- Photos PDF not digitized (PNG placeholder returned); substitute photos embedded in nomination Text PDF pp.25-31 viewed and cited
- Diamond door light, steeple notches, chinking poles not modeled at this scale; board shutters added in independent review
- Log colour estimated from B/W photos

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000980 Ressler, Guy, Homestead House - manual review**

Sources actually read/viewed: Text S7; Photos PDF not digitized (PNG placeholder) - substitute Text-PDF photos pp.25,27,29,31.
Nomination Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000980.pdf
Nomination Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000980.pdf
Script: pipeline/manual/12000980.py (bespoke; _batch2_builder footprint-rooted)
Renders: render1, render2 ()

### Render vs photo iteration
Render1: fan roof read as pyramid/hip, shutter boxes misplaced slabs, stovepipes oversized. Render2/3: true front-gable prism, shutters removed (gap noted), stoop shrunk, stovepipes resized/repositioned perpendicular to ridge. Log courses, door offset right, window left match photo p.29. Footprint 30% longer than nomination dims - flagged.

Remaining gaps/mismatch: see bestModel.gaps and bestModel.footprintMismatch in
models/montana/by-gers/<gers>/metadata.json. Colours estimated where photos are
B/W and text is silent. No photo textures, no generic generator.

### Independent review (render3) — FIXED/PASS

Render2 porch slab floated across door/window and stovepipes were dots. Removed slab (stoop is sheltered by purlin overhang, text), extended front roof overhang +1.25m with exposed purlin ends, added board shutters (Photos pp.29,31), taller staggered stovepipes, panel openings. Render3 (az20) vs Text-PDF pp.29,31: front gable, window-left/door-right with shutters, metal roof, 2 pipes match. Footprint ~30% long still flagged.
Renders: render3 added; metadata iterations/renders/bytes updated by rerun.
