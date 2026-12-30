---
nrhp_ref: '100010438'
nrhp_refs_all:
- '100010438'
name: Alderway Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 521-539 SW Broadway
gers_id: 3d1f4ee5-30d9-43f5-aab7-5e5d3768c198
status: finished
publishable: true
held_reason: null
lon: -122.67955508333334
lat: 45.52028103333333
eave_height_m: 15.2
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010438.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010438.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010438
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable-substitute, not held. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100010438.py
model_file: models/oregon/multnomah/models-by-gers/3d1f4ee5-30d9-43f5-aab7-5e5d3768c198.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67955508333334
  lat: 45.52028103333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000003bd0f9df80ab5ec0b9a40f0297c2464006da780b7fab5ec036e0980a96c24640d3eccbe37aab5ec0d8f73cda93c246401cea1ca878ab5ec092d0f12c9cc2464084cd4aa47eab5ec0debded539fc246403bd0f9df80ab5ec0b9a40f0297c24640
  bbox:
  - -122.6797409
  - 45.5201371
  - -122.6792393
  - 45.5204873
  index_anchor_offset_m: 6.13
---

# 100010438 — Alderway Building

521-539 SW Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `3d1f4ee5-30d9-43f5-aab7-5e5d3768c198`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010438.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination PDFs .bad/not digitized - NO nomination text/photos read; bay counts/peaks/penthouse placement inferred from substitute descriptions, needs nomination review when digitized
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable-substitute, not held. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100010438 Alderway Building, Portland — manual review**

Sources: SUBSTITUTE labelled: nomination Text/Photos .bad in cache, not digitized. Web: Melvin Mark + Portland LU decision (4st+penthouse Chicago School, yellow brick/terra-cotta/dark-green, grid windows, peaks, Romanesque top). No nomination read.

Iteration: Render1 flat-roof fan/penthouse sunken, peaks floating: parapet band, penthouse enlarged, peaks lowered. Render2 viewed: grid facades/base/cap/peaks read; penthouse top painter artifact noted.

Gaps/held: Bay counts/peaks/penthouse inferred from substitute; needs nomination check when digitized. Publishable with substitute label, not held.

Script: pipeline/manual/100010438.py; renders render1 / render2. Independent review done (iteration 3, below).

Independent review (iteration 3, reviewer did not sculpt): Sources: SUBSTITUTE only: nomination cache .bad/not digitized, no nomination read; Melvin Mark Alderway page + Portland LU decision via search viewed; render2 viewed; reviewer did not sculpt.
Fixes: Closed open flat roof; penthouse aligned to Broadway edge, set back, glazed, ~2600sf substitute size (render2 misaligned tan prism); ornamental peaks smaller terra-cotta trim not green cones.
Render3 viewed: render3. Remaining gaps: Bay counts/peaks/penthouse placement inferred from substitute; penthouse top painter artifact remains; needs nomination check when digitized.
Verdict: publishable-substitute, not held.
