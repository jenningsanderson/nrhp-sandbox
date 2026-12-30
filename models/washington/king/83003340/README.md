---
nrhp_ref: '83003340'
nrhp_refs_all:
- '83003340'
name: Hull Building
state: washington
county: King
county_slug: king
city: Seattle
address: 2401--2405 1st Ave.
gers_id: 0865d4b5-6760-4ac0-91f2-22b86c399792
status: finished
publishable: true
held_reason: null
lon: -122.3482128
lat: 47.6140991
eave_height_m: 15.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003340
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

# 83003340 — Hull Building

2401--2405 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `0865d4b5-6760-4ac0-91f2-22b86c399792`. Anchor (footprint vertex-mean) [-122.3482128, 47.6140991]. Eave 15.0 m, total 17.0 m.

## Evidence

S7: 1889 60x70ft 3-story red brick, stone foundation, sandstone trim, detailed spandrels; Photo p1 viewed: 4-level corner block, arched top windows, storefront.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Basement/areaway omitted.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
