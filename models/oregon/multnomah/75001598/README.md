---
nrhp_ref: '75001598'
nrhp_refs_all:
- '75001598'
name: St. James Lutheran Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1315 SW Park Ave.
gers_id: ca797e42-e80f-4fce-94b0-fb412911f23c
status: finished
publishable: true
held_reason: null
lon: -122.6837146
lat: 45.5155924
eave_height_m: 6.8
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001598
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
source_script: pipeline/manual/75001598.py
model_file: models/oregon/multnomah/models-by-gers/ca797e42-e80f-4fce-94b0-fb412911f23c.gltf
index: models/oregon/multnomah/index.yaml
---

# 75001598 — St. James Lutheran Church

1315 SW Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ca797e42-e80f-4fce-94b0-fb412911f23c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001598.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Sub-volume split chapel/main/education inferred from footprint shape + photo; roof material not stated, dark inferred

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001598 St. James Lutheran Church, Portland — REVIEW**

Status: **publishable**
Evidence: Cache Text read + Photo viewed (looking west). 1891 chapel + 1908 main church Late Gothic Revival coursed ashlar Tenino sandstone, belt course, great east stained window, buttresses, cross apex; NE tower removed 1951 and absent; 1958 education wing concrete/marble with full-height glass.
Iteration: Render1 gable recessed behind footprint wall, buttresses floating, education glass on wrong face. Render2 main gable flush with east footprint edge, education wing on south frontage with glass front, chapel behind; reads as photo (glass wing left, stone gable right).
Gaps: Chapel/main/education split inferred from footprint+photo; roof material unstated.
Script: `pipeline/manual/75001598.py` · Renders: render1/render2

### Independent review (iteration 3, reviewer did not sculpt)
Verdict: **publishable**
Findings: Cache Text (5pp) read + Photos viewed (east front looking west; east/north corner after tower removal). Largest discrepancies: education-wing glass full-height vs upper glass band over marble base/entry; lower east window row wrong count; apex cross/pinnacles missing; north arched door undersized.
Render3 fixes: education glass upper band only (11 mullioned panels) with marble-base entry; 2+3+2 lower window row; gable-shoulder pinnacles and larger apex cross; taller north arched door with trim. Render3 viewed: east front reads as photo (glass wing left, stone gable right); chapel/north great window and sub-volume split remain inferred.
Script rerun as iteration 3; render3 viewed. Renders: render1/render2/render3
