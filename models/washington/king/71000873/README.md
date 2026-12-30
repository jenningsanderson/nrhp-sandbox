---
nrhp_ref: '71000873'
nrhp_refs_all:
- '71000873'
name: Butterworth Building
state: washington
county: King
county_slug: king
city: Seattle
address: 1921 1st Ave.
gers_id: 65eeb771-b2f1-41b9-91eb-57745a9a1f80
status: finished
publishable: true
held_reason: null
lon: -122.3423725
lat: 47.6105737
eave_height_m: 15.5
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000873.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000873.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000873
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.5
  mean: 3.3
  review_status: same-agent critical judge; independent review pending
  judge_summary: Brick block, arched ground openings, flat parapet; upper bays sparse
    in render.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 71000873 — Butterworth Building

1921 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `65eeb771-b2f1-41b9-91eb-57745a9a1f80`. Anchor (footprint vertex-mean) [-122.3423725, 47.6105737]. Eave 15.5 m, total 16.2 m.

## Evidence

S7 (OCR poor): brick, ~2 stories front/4 at alley, 1905 mortuary; Photo viewed: 4-story brick commercial block, arched ground openings, regular upper bays, flat parapet (centre building).

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

S7 OCR degraded; bay count from photo; rear stable level not modelled.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 3.5, mean 3.3. Brick block, arched ground openings, flat parapet; upper bays sparse in render.

Largest fix: Densify upper bay rhythm.
