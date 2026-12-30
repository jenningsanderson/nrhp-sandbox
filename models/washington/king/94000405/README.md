---
nrhp_ref: '94000405'
nrhp_refs_all:
- '94000405'
name: Faust--Ryan House
state: washington
county: King
county_slug: king
city: Bothell
address: 18604 104th Ave.
gers_id: ab015ddf-ad47-4649-af95-266eacf18e43
status: finished
publishable: true
held_reason: null
lon: -122.20006
lat: 47.7635546
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000405
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint: 3.0
  mean: 3.2
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 94000405 — Faust--Ryan House

18604 104th Ave., Bothell, King County, Washington.

Status **finished**. GERS `ab015ddf-ad47-4649-af95-266eacf18e43`. Anchor (footprint vertex-mean) [-122.20006, 47.7635546]. Eave 4.6 m, total 7.8 m.

## Evidence

S7: stucco/brick/stone Craftsman, pitched gable wide open eaves, exposed rafters, knee-brace porch, arches; Photo p1 viewed: front gable, arched entry porch, arched windows.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Match provisional low score; rafter detail omitted.

## Judge / review summary

Scores massing 3.0, openings 3.0, features 3.5, materials 3.5, footprint fit 3.0, mean 3.2. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
