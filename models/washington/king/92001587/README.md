---
nrhp_ref: '92001587'
nrhp_refs_all:
- '92001587'
name: Fremont Building
state: washington
county: King
county_slug: king
city: Seattle
address: 3419 Fremont Ave. N.
gers_id: 291335b9-17ec-4fea-8225-f6d301782b05
status: finished
publishable: true
held_reason: null
lon: -122.3501563
lat: 47.6502813
eave_height_m: 8.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001587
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

# 92001587 — Fremont Building

3419 Fremont Ave. N., Seattle, King County, Washington.

Status **finished**. GERS `291335b9-17ec-4fea-8225-f6d301782b05`. Anchor (footprint vertex-mean) [-122.3501563, 47.6502813]. Eave 8.5 m, total 9.5 m.

## Evidence

S7: wood-frame commercial, rusticated concrete, brick/concrete foundation, flat tar roof; Photo p1 viewed: 2-story curved-corner storefront block, regular upper windows.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Curved corner squared.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
