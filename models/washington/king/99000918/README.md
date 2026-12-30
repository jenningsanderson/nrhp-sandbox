---
nrhp_ref: '99000918'
nrhp_refs_all:
- '99000918'
name: Entwistles, David and Martha, House
state: washington
county: King
county_slug: king
city: Carnation
address: 32021 E. Entwistle St.
gers_id: dcd3fa83-210d-4ca6-9f79-3acdb83c48d4
status: finished
publishable: true
held_reason: null
lon: -121.9098652
lat: 47.647591
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000918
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
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint: 3.5
  mean: 3.4
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 99000918 — Entwistles, David and Martha, House

32021 E. Entwistle St., Carnation, King County, Washington.

Status **finished**. GERS `dcd3fa83-210d-4ca6-9f79-3acdb83c48d4`. Anchor (footprint vertex-mean) [-121.9098652, 47.647591]. Eave 4.6 m, total 7.8 m.

## Evidence

S7: weatherboard house, cedar shingle roof, concrete foundation; Photo p1 viewed: Craftsman 1.5-story, wide hip roof, shed dormer, stone porch piers, diamond attic windows.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Diamond windows simplified to dormer.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.5, mean 3.4. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
