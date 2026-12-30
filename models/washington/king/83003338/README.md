---
nrhp_ref: '83003338'
nrhp_refs_all:
- '83003338'
name: Eagles Auditorium Building
state: washington
county: King
county_slug: king
city: Seattle
address: 1416 7th Ave.
gers_id: a1f94313-6af0-4929-8b8b-e1e8ac31ad96
status: finished
publishable: true
held_reason: null
lon: -122.3324074
lat: 47.6110532
eave_height_m: 26.0
total_height_m: 29.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003338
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
    footprint: 4.0
  mean: 3.5
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 83003338 — Eagles Auditorium Building

1416 7th Ave., Seattle, King County, Washington.

Status **finished**. GERS `a1f94313-6af0-4929-8b8b-e1e8ac31ad96`. Anchor (footprint vertex-mean) [-122.3324074, 47.6110532]. Eave 26.0 m, total 29.0 m.

## Evidence

S7: 6-story Eagles auditorium 120x175ft, steel/concrete, beige blue-flecked terra cotta, rusticated base with storefronts, giant pilasters 4 stories to cornice, segmental arch pediments; Photo p1 viewed corner.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Pilasters/pediments simplified to belt/cornice; Overture h96.7 rejected.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 4.0, mean 3.5. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
