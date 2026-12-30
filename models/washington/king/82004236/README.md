---
nrhp_ref: '82004236'
nrhp_refs_all:
- '82004236'
name: Grand Pacific Hotel
state: washington
county: King
county_slug: king
city: Seattle
address: 1115--1117 1st Ave.
gers_id: fdece53d-fe5f-4d0e-9fe4-d47cf40a60b6
status: finished
publishable: true
held_reason: null
lon: -122.3376278
lat: 47.6056992
eave_height_m: 21.0
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004236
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

# 82004236 — Grand Pacific Hotel

1115--1117 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `fdece53d-fe5f-4d0e-9fe4-d47cf40a60b6`. Anchor (footprint vertex-mean) [-122.3376278, 47.6056992]. Eave 21.0 m, total 23.0 m.

## Evidence

S7: brick hotel sloping site, 4-story First Ave facade / 6-story rear, rusticated limestone, 2-story arcade 9 piers 8 round arches; Photo p1 viewed under scaffold (same as Colonial).

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Slope simplified full height; arcade as ground arches.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
