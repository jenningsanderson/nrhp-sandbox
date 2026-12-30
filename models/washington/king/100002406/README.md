---
nrhp_ref: '100002406'
nrhp_refs_all:
- '100002406'
name: Century 21-Washington State Coliseum
state: washington
county: King
county_slug: king
city: Seattle
address: 305 Harrison St.
gers_id: 6b84f241-cc2a-429a-800f-8afba3e46d34
status: finished
publishable: true
held_reason: null
lon: -122.3540239
lat: 47.6221093
eave_height_m: 17.0
total_height_m: 32.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002406
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Text-only; square coliseum, hyperbolic-paraboloid-approx roof,
    glass walls; footprint includes plaza.
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint: 2.5
  mean: 3.2
  review_status: same-agent critical judge; independent review pending
  judge_summary: Text-only; square coliseum, hyperbolic-paraboloid-approx roof, glass
    walls; footprint includes plaza.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 100002406 — Century 21-Washington State Coliseum

305 Harrison St., Seattle, King County, Washington.

Status **finished**. GERS `6b84f241-cc2a-429a-800f-8afba3e46d34`. Anchor (footprint vertex-mean) [-122.3540239, 47.6221093]. Eave 17.0 m, total 32.0 m.

## Evidence

S7: square plan ~400ft, hyperbolic paraboloid roof spanning 340ft, aluminium panels, cruciform monitor at apex, tripodal buttresses mid-facade, V piers corners, glass curtain walls recessed under edge beams. Photos not digitized — text-only.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Hyperbolic paraboloid approximated by shallow pyramid; footprint polygon includes plaza (183m), square 104m form centred; curtain-wall canting simplified.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 2.5, mean 3.2. Text-only; square coliseum, hyperbolic-paraboloid-approx roof, glass walls; footprint includes plaza.

Largest fix: True HP roof curvature and buttresses.
