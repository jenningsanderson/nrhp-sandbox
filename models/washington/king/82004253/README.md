---
nrhp_ref: '82004253'
nrhp_refs_all:
- '82004253'
name: Seattle Public Library
state: washington
county: King
county_slug: king
city: Seattle
address: 7364 E. Green Lake Dr., N.
gers_id: d50601bd-6f0b-45a9-a6b8-c92915499ac7
status: finished
publishable: true
held_reason: null
lon: -122.3266191
lat: 47.6815242
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004253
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

# 82004253 — Seattle Public Library

7364 E. Green Lake Dr., N., Seattle, King County, Washington.

Status **finished**. GERS `d50601bd-6f0b-45a9-a6b8-c92915499ac7`. Anchor (footprint vertex-mean) [-122.3266191, 47.6815242]. Eave 6.5 m, total 9.5 m.

## Evidence

S7: Carnegie Green Lake 1 story daylight basement hip tile roof skylight, smooth stucco cast bas-relief, metal-glass porch canopy; Photo p1 viewed classical facade.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Skylight simplified clerestory.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
