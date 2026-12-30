---
nrhp_ref: '92001316'
nrhp_refs_all:
- '92001316'
name: St. James Episcopal Church
state: oregon
county: Coos
county_slug: coos
city: Coquille
address: 210 E. Third St.
gers_id: 2b3b49f5-3a03-49ab-aec0-1f4cf9b6494e
status: finished
publishable: true
held_reason: null
lon: -124.1865338
lat: 43.1772062
eave_height_m: 4.3
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001316
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001316.py
model_file: models/oregon/coos/models-by-gers/2b3b49f5-3a03-49ab-aec0-1f4cf9b6494e.gltf
index: models/oregon/coos/index.yaml
---

# 92001316 — St. James Episcopal Church

210 E. Third St., Coquille, Coos County, Oregon.

Status **finished**. GERS `2b3b49f5-3a03-49ab-aec0-1f4cf9b6494e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001316.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- U-plan sub-volume boundaries inferred from footprint notches; cupola height estimated from photo proportions

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001316 St. James Episcopal Church, Coquille — REVIEW**

Status: **publishable**
Evidence: Cache Text read + Photos viewed (south front, west gable, parish hall). 1897 Gothic Revival white shiplap, steep shake gable nave+chancel, south cross-gable entry wing, stained glass, hexagonal copper-spired cupola, north shingle parish hall, flat east classroom wing; U-plan footprint-rooted.
Iteration: Render1 viewed from NW, U-notch open hole, cross tiny. Render2 from SW photo viewpoint, connector roof filled notch, cross enlarged; reads as photo (white nave, entry wing, spire, parish/east wings behind).
Gaps: Sub-volume boundaries inferred from footprint notches; cupola height from photo proportions; Overture height 4.45m eave-scale only.
Script: `pipeline/manual/92001316.py` · Renders: render1/render2

### Independent review (iteration 3, reviewer did not sculpt)
Verdict: **publishable**
Findings: Cache Text (21pp) read + Photos viewed (south front, south side, west gable/parish hall, courtyard). Largest discrepancies in render2: hexagonal spire stubby with floating cross vs tall slender copper spire in photos; south nave windows tall slits vs small windows; entry wing low; parish-hall roof too high/dominant.
Render3 fixes: narrowed/raised cupola+spire (total 13.3->16.5m) with attached thicker cross; taller entry wing with recessed door trim and wider steps; south windows shortened/raised; parish ridge lowered 6.1->5.4m. Render3 viewed: spire/cross now read as photo; remaining gaps U-plan sub-volumes inferred, east classroom wing plain.
Script rerun as iteration 3; render3 viewed. Renders: render1/render2/render3
