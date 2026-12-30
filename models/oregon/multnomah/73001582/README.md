---
nrhp_ref: '73001582'
nrhp_refs_all:
- '73001582'
name: Pioneer Courthouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 520 SW Morrison St.
gers_id: 582abab3-97fb-49f1-a775-2aa8e738cfc3
status: finished
publishable: true
held_reason: null
lon: -122.6783966
lat: 45.5185852
eave_height_m: 13.3
total_height_m: 19.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001582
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
source_script: pipeline/manual/73001582.py
model_file: models/oregon/multnomah/models-by-gers/582abab3-97fb-49f1-a775-2aa8e738cfc3.gltf
index: models/oregon/multnomah/index.yaml
---

# 73001582 — Pioneer Courthouse

520 SW Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `582abab3-97fb-49f1-a775-2aa8e738cfc3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001582.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Pilaster rhythm simplified to projecting centres + bands; cupola rebuilt form (absent in some photo eras) from text
- Render1: pediments/cupola read too small vs photo - pediment raised, cupola enlarged/lightened, ridge lowered

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73001582 Pioneer Courthouse — REVIEW**

Status: **publishable**

Evidence: Text+Photos cache read/viewed (facade/interior). Stone block+1903 wings, rusticated basement, arched/tall/square window tiers, pedimented centres, hip roof, octagonal cupola.

Iteration (render1 -> render2, vs photo): Render1 pediments/cupola too small; raised pediment, enlarged/lightened cupola, lowered ridge. Render2 reads as pedimented stone courthouse vs facade photo.

Gaps/held: Pilasters simplified; cupola from text (absent in some eras).

Script: `pipeline/manual/73001582.py` · Renders: render1, render2

### Independent review (render3, 2026-12-27)

Reviewer did not sculpt the original. Cache nomination text read and
photos viewed (substitute sources labelled where NPS not digitized);
render2 compared against photos.

Largest defect: Pediments small floating triangles, cupola squat, only 2 chimneys vs text 4 per east/west side.

Fix: Widened/raised pediments with sloped roof returns, taller glazed cupola drum+dome, 8 roof-rooted chimneys. Reran `python3 pipeline/manual/73001582.py 3` -> render3,
viewed render3. Metadata iterations=3 with `independentReview` record.

Verdict: **publishable**.
