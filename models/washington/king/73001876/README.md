---
nrhp_ref: '73001876'
nrhp_refs_all:
- '73001876'
name: Fire Station No. 18
state: washington
county: King
county_slug: king
city: Seattle
address: 5427 Russell Ave., NW
gers_id: 58e2128c-1fa6-45d6-871d-c683af91ccf2
status: finished
publishable: true
held_reason: null
lon: -122.3831436
lat: 47.6683323
eave_height_m: 9.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001876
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
    features: 3.0
    materials: 3.5
    footprint: 3.5
  mean: 3.4
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: identity reads, detail simplified in gaps.
    Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 73001876 — Fire Station No. 18

5427 Russell Ave., NW, Seattle, King County, Washington.

Status **finished**. GERS `58e2128c-1fa6-45d6-871d-c683af91ccf2`. Anchor (footprint vertex-mean) [-122.3831436, 47.6683323]. Eave 9.0 m, total 11.0 m.

## Evidence

S7: red brick 2.5-story fire station, square hose tower with stone/brick railing, central stepped gables front+sides, 1-story watch office; Photo p1 viewed tower+stepped gable.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Stepped gables simplified to cross gable.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
