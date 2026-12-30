---
nrhp_ref: '86000066'
nrhp_refs_all:
- '86000066'
name: House at 301 Eighth Avenue, South
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 301 Eighth Ave. S
gers_id: 54a095f8-2922-4bb5-82a2-3acbff6d790b
status: finished
publishable: true
held_reason: null
lon: -109.42822171428573
lat: 47.061592857142855
eave_height_m: 4.74
total_height_m: 10.74
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000066
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000066.py
model_file: models/montana/fergus/models-by-gers/54a095f8-2922-4bb5-82a2-3acbff6d790b.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.42822171428573
  lat: 47.061592857142855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000f5bef1b5675b5bc015014eefe287474054e1cff0665b5bc0207bbdfbe3874740959c137b685b5bc0376f9c14e68747404c6e14596b5b5bc0fdd8243fe2874740d7a546e8675b5bc0293c6876dd874740d8f335cb655b5bc028d4d347e0874740f5bef1b5675b5bc015014eefe2874740
  bbox:
  - -109.428427
  - 47.061446
  - -109.428088
  - 47.061709
  index_anchor_offset_m: 4.36
---

# 86000066 — House at 301 Eighth Avenue, South

301 Eighth Ave. S, Lewistown, Fergus County, Montana.

Status **finished**. GERS `54a095f8-2922-4bb5-82a2-3acbff6d790b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached two-story residence has a steep pitch intersecting gable roof
- plan of the gable roof is in the form of a Greek cross
- full width shed roof protects an enclosed porch under the gable to the southwest
- two brick corbelled chimneys penetrate the roof ridge on either side of the intersection
- fascia is supported by numerous truss shaped barge brackets
- eaves of the roof are flared

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM hexagon ~25.7x29.1m merged lot/block; sculpted 10.6x11m evidence scale centred, front axis -45deg.
- Eave 5.0/ridge 9.2 photo-ratio; Overture ML height 4.74 low. Left upper window inferred (tree in photo); side/rear fenestration inferred; half-timber panels/brackets simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
