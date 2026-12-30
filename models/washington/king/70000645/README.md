---
nrhp_ref: '70000645'
nrhp_refs_all:
- '70000645'
name: Pioneer Hall
state: washington
county: King
county_slug: king
city: Seattle
address: 1642 43rd Ave., E.
gers_id: 3973aa0f-0493-4d85-960d-3143d7e6b28d
status: finished
publishable: true
held_reason: null
lon: -122.2767755
lat: 47.6346016
eave_height_m: 10.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000645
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

# 70000645 — Pioneer Hall

1642 43rd Ave., E., Seattle, King County, Washington.

Status **finished**. GERS `3973aa0f-0493-4d85-960d-3143d7e6b28d`. Anchor (footprint vertex-mean) [-122.2767755, 47.6346016]. Eave 10.0 m, total 12.0 m.

## Evidence

S7: 2-story late Victorian brick masonry hall; Photo p1 viewed narrow brick facade arched ground openings, cornice. Footprint long thin 34.7x10.5.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Hall interior omitted.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
