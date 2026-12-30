---
nrhp_ref: '75001857'
nrhp_refs_all:
- '75001857'
name: Northern Life Tower
state: washington
county: King
county_slug: king
city: Seattle
address: 1212 3rd Ave.
gers_id: be8a46ac-4cba-49d7-8197-0da742bc9db8
status: finished
publishable: true
held_reason: null
lon: -122.3354011
lat: 47.6077108
eave_height_m: 96.0
total_height_m: 100.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001857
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

# 75001857 — Northern Life Tower

1212 3rd Ave., Seattle, King County, Washington.

Status **finished**. GERS `be8a46ac-4cba-49d7-8197-0da742bc9db8`. Anchor (footprint vertex-mean) [-122.3354011, 47.6077108]. Eave 96.0 m, total 100.0 m.

## Evidence

S7: 1928 27-story steel-frame skyscraper, 327ft above street; Photo p1 viewed stepped Gothic tower. Match provisional, footprint named Seattle Tower (same building).

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Provisional match; stepping simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
