---
nrhp_ref: '95000188'
nrhp_refs_all:
- '95000188'
name: Kirk, Lilly, House
state: washington
county: King
county_slug: king
city: Bothel
address: 19619 100th Ave. NE
gers_id: b3302ef7-693e-44b2-8150-c767e9f1bfa4
status: finished
publishable: true
held_reason: null
lon: -122.2092769
lat: 47.7706627
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000188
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

# 95000188 — Kirk, Lilly, House

19619 100th Ave. NE, Bothel, King County, Washington.

Status **finished**. GERS `b3302ef7-693e-44b2-8150-c767e9f1bfa4`. Anchor (footprint vertex-mean) [-122.2092769, 47.7706627]. Eave 4.4 m, total 7.6 m.

## Evidence

S7: 1923 Craftsman 1.5-story wood shingle house, brick chimney; Photo p1 viewed: gable roof, deep porch, shingle siding.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Porch detail simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
