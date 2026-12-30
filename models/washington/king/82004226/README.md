---
nrhp_ref: '82004226'
nrhp_refs_all:
- '82004226'
- '86003139'
name: Eddy, James G., House and Grounds
state: washington
county: King
county_slug: king
city: Medina
address: 1005 Evergreen Point Rd.
gers_id: 004e3f16-5a40-4eea-8905-fe9405555a45
status: finished
publishable: true
held_reason: null
lon: -122.2409113
lat: 47.6196642
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004226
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
    footprint: 3.5
  mean: 3.5
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 82004226 — Eddy, James G., House and Grounds

1005 Evergreen Point Rd., Medina, King County, Washington.

Status **finished**. GERS `004e3f16-5a40-4eea-8905-fe9405555a45`. Anchor (footprint vertex-mean) [-122.2409113, 47.6196642]. Eave 6.5 m, total 9.5 m.

## Evidence

S7: large 2-story wood-frame residence, cedar shingle siding, brick chimney, garden/lake facades, dining porch; Photo p1 viewed: long low white house, central portico, dormered roof.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Grounds excluded; duplicate NRHP ref 86003139 same building/GERS.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.5. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
