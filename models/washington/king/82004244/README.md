---
nrhp_ref: '82004244'
nrhp_refs_all:
- '82004244'
name: National Building
state: washington
county: King
county_slug: king
city: Seattle
address: 1006--1024 Western Ave.
gers_id: 708cb49d-7e35-45f8-b294-5a11013a1259
status: finished
publishable: true
held_reason: null
lon: -122.3374131
lat: 47.6048202
eave_height_m: 24.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004244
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

# 82004244 — National Building

1006--1024 Western Ave., Seattle, King County, Washington.

Status **finished**. GERS `708cb49d-7e35-45f8-b294-5a11013a1259`. Anchor (footprint vertex-mean) [-122.3374131, 47.6048202]. Eave 24.0 m, total 26.0 m.

## Evidence

S7: 6-story brick, 9 piers/pilasters, horizontal window bands upper 5 stories, brick spandrels, loading dock; Photo p1 viewed corner block.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Fire escapes omitted.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
