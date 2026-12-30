---
nrhp_ref: '86000061'
nrhp_refs_all:
- '86000061'
name: Ayers House
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 316 Eighth Ave. S
gers_id: b65b830f-08f4-4a4d-9433-2fd1156861ac
status: finished
publishable: true
held_reason: null
lon: -109.4272884
lat: 47.0617472
eave_height_m: 5.22
total_height_m: 9.12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000061
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000061.py
model_file: models/montana/fergus/models-by-gers/b65b830f-08f4-4a4d-9433-2fd1156861ac.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.4272884
  lat: 47.0617472
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000002840f255a5b5bc04e97c5c4e68747405be9b5d9585b5bc05b79c9ffe4874740aad4ec81565b5bc04e637b2de8874740382d78d1575b5bc0418177f2e987474002840f255a5b5bc04e97c5c4e6874740
  bbox:
  - -109.427377
  - 47.061676
  - -109.427155
  - 47.061827
  index_anchor_offset_m: 1.76
---

# 86000061 — Ayers House

316 Eighth Ave. S, Lewistown, Fergus County, Montana.

Status **finished**. GERS `b65b830f-08f4-4a4d-9433-2fd1156861ac`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000061.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1-1/2 story detached brick residence
- steeply sloped gable roof with a very large shed dormer on each downslope
- front entry to the southeast is right of center
- two-color brick with a dark brick wainscot, corbel table at the floor line
- stuccoed gable end on the southeast wall includes a psuedo half timber pattern
- tiny diamond pattern casement windows near the peak of the gable

## Gaps

- Provisional match (low confidence); footprint 15.3x8.5m taken as house extent.
- Eave 3.0/ridge 7.7 photo-ratio (Overture 5.22 neither eave nor ridge); half-timber/scalloped barge simplified; soldier/quoins/rowlock brick detail not modelled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
