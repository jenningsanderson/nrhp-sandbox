---
nrhp_ref: '94001436'
nrhp_refs_all:
- '94001436'
name: Brandes House
state: washington
county: King
county_slug: king
city: Issaquah
address: 2202 212th Ave. SE.
gers_id: 1a64ccd9-6672-450d-b902-56a03425e7ec
status: finished
publishable: true
held_reason: null
lon: -122.055202
lat: 47.5773517
eave_height_m: 3.4
total_height_m: 3.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001436.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001436.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001436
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
    features: 3.0
    materials: 3.5
    footprint: 3.5
  mean: 3.3
  review_status: same-agent critical judge; independent review pending
  judge_summary: Low flat-roof pavilion with glass walls matches photo.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 94001436 — Brandes House

2202 212th Ave. SE., Issaquah, King County, Washington.

Status **finished**. GERS `1a64ccd9-6672-450d-b902-56a03425e7ec`. Anchor (footprint vertex-mean) [-122.055202, 47.5773517]. Eave 3.4 m, total 3.8 m.

## Evidence

S7: 1-story horizontal house, flat steel roof wide cantilevered eaves, expanses of glass mitered corners, battered rose-beige cinder block; Photo p1 viewed: low flat-roof pavilion in trees, glass walls.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Battered block walls modelled vertical; interior court not modelled.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 3.5, mean 3.3. Low flat-roof pavilion with glass walls matches photo.

Largest fix: Mitered glass corners simplified.
