---
nrhp_ref: '82004222'
nrhp_refs_all:
- '82004222'
name: Dr. Trueblood House
state: washington
county: King
county_slug: king
city: Kirkland
address: 127 7th Ave.
gers_id: 6fc2c7b0-bbc1-4658-b818-23b98f7a60fc
status: finished
publishable: true
held_reason: null
lon: -122.2065598
lat: 47.680208
eave_height_m: 6.5
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004222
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
    footprint: 4.0
  mean: 3.6
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 82004222 — Dr. Trueblood House

127 7th Ave., Kirkland, King County, Washington.

Status **finished**. GERS `6fc2c7b0-bbc1-4658-b818-23b98f7a60fc`. Anchor (footprint vertex-mean) [-122.2065598, 47.680208]. Eave 6.5 m, total 9.7 m.

## Evidence

S7: 31x33ft, 2 full stories+attic, high offset gable wood shakes, wood frame, porch with separate roof; Photo p1 viewed: gabled house, bay window, porch behind fence/trees.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Offset gable centred; unseen elevations inferred.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 4.0, mean 3.6. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
