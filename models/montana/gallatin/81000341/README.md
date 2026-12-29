---
nrhp_ref: '81000341'
nrhp_refs_all:
- '81000341'
name: Pass Creek School
state: montana
county: Gallatin
county_slug: gallatin
city: Belgrade
address: NE of Belgrade
gers_id: 66b4cbd1-685d-4cf7-988d-236c846ef7ef
status: finished
publishable: true
held_reason: null
lon: -111.0982446
lat: 45.9772254
eave_height_m: 2.7
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000341
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'ML footprint L-shape: east block 7.3x12.7m merges vestibule+main at full width
    (photo vestibule narrower/inset, modeled inset) plus unexplained NW bump x[-6.5,-3] y[2.6,5.9] with
    no nomination/photo evidence (possible teacherage/shed merge) left empty.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/81000341.py
model_file: models/montana/gallatin/models-by-gers/66b4cbd1-685d-4cf7-988d-236c846ef7ef.gltf
index: models/montana/gallatin/index.yaml
---

# 81000341 — Pass Creek School

NE of Belgrade, Belgrade, Gallatin County, Montana.

Status **finished**. GERS `66b4cbd1-685d-4cf7-988d-236c846ef7ef`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000341.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- simple, rectangular frame structure with a band of windows on the east side
- An enclosed vestibule has been added onto the gable ended form
- Directly to the west of the building is a teacherage of similar form

## Footprint mismatch

ML footprint L-shape: east block 7.3x12.7m merges vestibule+main at full width (photo vestibule narrower/inset, modeled inset) plus unexplained NW bump x[-6.5,-3] y[2.6,5.9] with no nomination/photo evidence (possible teacherage/shed merge) left empty.

## Gaps

- West/north fenestration inferred (only SE photo); teacherage west not modeled (separate building)
- Heights by photo proportion; Overture ML height 2.70m/manifest total 4.53m treated as low estimate
- Sign board blank (no lettering); exact vestibule width/depth estimated from photo

## Judge / review summary

_No judge/review summary recorded in index.yaml._
