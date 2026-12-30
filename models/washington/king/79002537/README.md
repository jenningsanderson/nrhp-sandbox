---
nrhp_ref: '79002537'
nrhp_refs_all:
- '79002537'
name: Ferry, Pierre P., House
state: washington
county: King
county_slug: king
city: Seattle
address: 1531 10th Ave., E.
gers_id: dee7f2d9-26aa-4e7e-b889-b1a33dbd6c79
status: finished
publishable: true
held_reason: null
lon: -122.320579
lat: 47.6330604
eave_height_m: 8.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002537.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002537.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002537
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
    features: 3.5
    materials: 3.5
    footprint: 3.0
  mean: 3.3
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 79002537 — Ferry, Pierre P., House

1531 10th Ave., E., Seattle, King County, Washington.

Status **finished**. GERS `dee7f2d9-26aa-4e7e-b889-b1a33dbd6c79`. Anchor (footprint vertex-mean) [-122.320579, 47.6330604]. Eave 8.0 m, total 12.0 m.

## Evidence

S7: 2.5-story frame, rough sand stucco, half-timbering in gables, polygonal bays, recessed/covered porches heavy timber posts, wood shingle roof; Photo p1 viewed: turret-like bay, steep gables, porch.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Match provisional dist 87m, name matches; half-timber simplified.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.0, mean 3.3. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
