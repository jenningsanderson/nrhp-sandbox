---
nrhp_ref: '82003164'
nrhp_refs_all:
- '82003164'
name: Maudlow School
state: montana
county: Gallatin
county_slug: gallatin
city: Belgrade
address: Milwaukee Rd.
gers_id: f39e06c4-7b41-4a11-b705-5c771b370461
status: finished
publishable: true
held_reason: null
lon: -111.17146166
lat: 46.10763912
eave_height_m: 6.2
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003164
  review: pipeline/manual-review/82003164-REVIEW.md
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Legacy review verdict publishable recorded in judge_summary; no rubric scores and no JUDGE.md,
    so sculpting package verdict is UNJUDGED. Status field is separate.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint 8.6x13.4 m skewed parallelogram fits rectangular two-room plan; no text
    dimensions to check.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (assumptive match flagged).'
sculpt: sculpt.py
source_script: pipeline/manual/82003164.py
model_file: models/montana/gallatin/models-by-gers/f39e06c4-7b41-4a11-b705-5c771b370461.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.17146166
  lat: 46.10763912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/gallatin-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000a49f15bdf8ca5bc07bc674d7c80d4740091a3389faca5bc02239f471c80d4740fd4003fbf9ca5bc0fbb1497ec40d4740692b4025f8ca5bc0ddf4c2f8c40d4740a49f15bdf8ca5bc07bc674d7c80d4740
  bbox:
  - -111.1715415
  - 46.107559
  - -111.1713956
  - 46.1076917
  index_anchor_offset_m: 1.59
---

# 82003164 — Maudlow School

Milwaukee Rd., Belgrade, Gallatin County, Montana.

Status **finished**. GERS `f39e06c4-7b41-4a11-b705-5c771b370461`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003164.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story, detached, rectangular, frame two room school with clapboard siding and a gable roof
- west wall five windows upper / seven lower; east wall five upper / three lower + side door
- north wall central door with small window above on second level
- photo p.1: white clapboard, steep gable, 1909 SCHOOL DISTRICT 31 MAUDLOW sign, two chimneys

## Footprint mismatch

Footprint 8.6x13.4 m skewed parallelogram fits rectangular two-room plan; no text dimensions to check.

## Gaps

- Overture ML height 4.37 m rejected; eave/ridge by photo proportion
- South fenestration inferred; sign rendered as board, lettering not modelled
- Footprint parallelogram skew retained; roof centred on centroid

## Judge / review summary

Review verdicts: Verdict: publishable (assumptive match flagged).
