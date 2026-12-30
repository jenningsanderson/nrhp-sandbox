---
nrhp_ref: '89001863'
nrhp_refs_all:
- '89001863'
name: Klamath Falls City Library, Old
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 500 Klamath Ave.
gers_id: 20afedd2-932b-4ac3-a04f-92f0ace42631
status: finished
publishable: true
held_reason: null
lon: -121.7819755
lat: 42.2235465
eave_height_m: 7.05
total_height_m: 8.02
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001863
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89001863.py
model_file: models/oregon/klamath/models-by-gers/20afedd2-932b-4ac3-a04f-92f0ace42631.gltf
index: models/oregon/klamath/index.yaml
---

# 89001863 — Klamath Falls City Library, Old

500 Klamath Ave., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `20afedd2-932b-4ac3-a04f-92f0ace42631`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001863.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Leaded muntins/keystones simplified; railing only over portico (photo) not full parapet
- Wing-junction entrance placed on NW footprint edge6 per text facing NW

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001863 Klamath Falls City Library, Old — REVIEW**

Status: **publishable**
Evidence: Cache Text+Photos read/viewed. 1926 Period Georgian two-wing buff brick, flat roof, NW entrance portico w/ 4 Ionic columns+entablature+railing, fanlight casements upper.
Iteration: Render1 portico columns/entablature crowded, door oversized, pale trim slabs; columns moved out, entablature deepened, door narrowed, trim darkened. Render2 NW aspect vs facade photo; columns partly painter-occluded in render, present in glTF.
Gaps: Muntins/keystones simplified; railing over portico only.
Script: `pipeline/manual/89001863.py` · Renders: render1/render2

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **publishable**
Evidence: cache Text read, Photos viewed, render2/script/REVIEW/metadata inspected; render3 viewed after fix.
Largest discrepancy: Arched windows flanking NW portico on inner notch faces e5/e7 missing (concave outward() flips, panels() would bury them); photo shows fanlight windows either side of portico.
Fix (iteration 3): Added 2 arched upper + lower windows per inner face with true exterior normals. Render3 viewed: dark window strips flank entrance; portico columns present in glTF but painter-occluded in flat render (capital blocks/entablature visible) - renderer artifact, not geometry. L-wing footprint/entrance notch matches text/photo.
Renders: render1/render2/render3 · Metadata iterations=3, independentReview recorded.
