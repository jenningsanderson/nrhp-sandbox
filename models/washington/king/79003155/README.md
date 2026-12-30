---
nrhp_ref: '79003155'
nrhp_refs_all:
- '79003155'
name: Federal Office Building
state: washington
county: King
county_slug: king
city: Seattle
address: 909 1st Ave.
gers_id: 699b076f-b714-4003-bdd9-822b0d0ffdde
status: finished
publishable: true
held_reason: null
lon: -122.3363916
lat: 47.6041429
eave_height_m: 32.0
total_height_m: 44.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003155
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  mean: 3.4
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 79003155 — Federal Office Building

909 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `699b076f-b714-4003-bdd9-822b0d0ffdde`. Anchor (footprint vertex-mean) [-122.3363916, 47.6041429]. Eave 32.0 m, total 44.4 m.

## Evidence

S7: Modernistic Federal Office Building, tan terra-cotta base, red brick floors 2-5, tower floors 6-9 progressively smaller capped step pyramid, window bays, terra-cotta parapet; Photo p1 viewed stepped Art Deco massing.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint includes full block; stepping simplified to tower.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.4. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
