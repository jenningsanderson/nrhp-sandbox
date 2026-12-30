---
nrhp_ref: '99001453'
nrhp_refs_all:
- '99001453'
name: El Rio Apartment Hotel
state: washington
county: King
county_slug: king
city: Seattle
address: 1922-1928 9th Ave.
gers_id: 302b987c-d9fa-4058-9e77-239e8329b734
status: finished
publishable: true
held_reason: null
lon: -122.3345949
lat: 47.6161468
eave_height_m: 17.0
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001453
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint merged/modern, fit low; sign simplified.
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 2.0
  mean: 3.1
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 99001453 — El Rio Apartment Hotel

1922-1928 9th Ave., Seattle, King County, Washington.

Status **finished**. GERS `302b987c-d9fa-4058-9e77-239e8329b734`. Anchor (footprint vertex-mean) [-122.3345949, 47.6161468]. Eave 17.0 m, total 20.0 m.

## Evidence

S7: 5-story Art Deco apartment hotel, footprint 60x120ft, brick/stone/concrete; Photo p1 viewed: stepped parapet, regular bays, rooftop sign structure. Matched footprint is modern Childrens Research building, S7 dims centred on anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint merged/modern, fit low; sign simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
