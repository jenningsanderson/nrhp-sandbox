---
nrhp_ref: '87001346'
nrhp_refs_all:
- '87001346'
name: Oregon Caves Chateau
state: oregon
county: Josephine
county_slug: josephine
city: Oregon Caves National Monument
address: Off SR 46
gers_id: e24a691d-89cd-49f2-bf41-f77d40db07eb
status: finished
publishable: true
held_reason: null
lon: -123.4076281
lat: 42.09849
eave_height_m: 8.6
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001346
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001346.py
model_file: models/oregon/josephine/models-by-gers/e24a691d-89cd-49f2-bf41-f77d40db07eb.gltf
index: models/oregon/josephine/index.yaml
---

# 87001346 — Oregon Caves Chateau

Off SR 46, Oregon Caves National Monument, Josephine County, Oregon.

Status **finished**. GERS `e24a691d-89cd-49f2-bf41-f77d40db07eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001346.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Hillside level changes flattened to stone base; fire escape suggested, not detailed
- Render1: single roof slab, dormers buried - cross-gable masses added, dormers raised/enlarged

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001346 Oregon Caves Chateau — REVIEW**

Status: **publishable**

Evidence: Text+Photos read/viewed. Six-story hillside, cedar-bark walls, steep gables, shed+gabled dormers, north balconies/fire escape, log porch.

Iteration (render1 -> render2, vs photo): Render1 single roof slab/dormers buried; added cross-gable masses, raised dormers.

Gaps/held: Hillside levels flattened to stone base; fire escape suggested.

Script: `pipeline/manual/87001346.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Read as flat office block vs photo steep gables sweeping low over dark cedar-bark walls; balconies floating in render3 check.

Fix: Dropped cross-gable eaves to 6.2/raised ridges, darkened bark walls, lightened shingles, enlarged dormers/balconies and moved balconies/fire escape onto footprint, AZ60->8. Reran `python3 pipeline/manual/87001346.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **publishable**.
