---
nrhp_ref: '87001347'
nrhp_refs_all:
- '87001347'
name: Crater Lake Superintendent's Residence
state: oregon
county: Klamath
county_slug: klamath
city: Crater Lake National Park
address: Munson Valley
gers_id: 49ec490e-630a-4ff4-81f8-d879b52b1dc2
status: finished
publishable: true
held_reason: null
lon: -122.137481
lat: 42.9002234
eave_height_m: 2.9
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001347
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
source_script: pipeline/manual/87001347.py
model_file: models/oregon/klamath/models-by-gers/49ec490e-630a-4ff4-81f8-d879b52b1dc2.gltf
index: models/oregon/klamath/index.yaml
---

# 87001347 — Crater Lake Superintendent's Residence

Munson Valley, Crater Lake National Park, Klamath County, Oregon.

Status **finished**. GERS `49ec490e-630a-4ff4-81f8-d879b52b1dc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cross-plan footprint composed as centre+N/S wing volumes within envelope; boulder coursing not modelled
- Render1: chimney towered over roof and dormers buried - chimney slimmed/lowered, dormers enlarged

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001347 Crater Lake Superintendent's Residence — REVIEW**

Status: **publishable**

Evidence: Text+Photos read/viewed. Battered stone 1st story, steep shingle gables, board-batten gable ends, dormers, shed dormer, rubble chimney, terrace. Cross footprint composed centre+N/S wings.

Iteration (render1 -> render2, vs photo): Render1 chimney towered, dormers buried; slimmed/lowered chimney, enlarged dormers.

Gaps/held: Boulder coursing not modelled.

Script: `pipeline/manual/87001347.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Near-black roof slab and pale smooth stone vs photo weathered light shingles over boulder walls; ridges/chimney too tall.

Fix: Lightened shingle roof, darkened stone/wood, lowered ridges (7.4/7.0/6.0->6.9/6.5/5.4) and chimney to 7.45m. Reran `python3 pipeline/manual/87001347.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **publishable**.
