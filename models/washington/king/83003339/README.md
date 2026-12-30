---
nrhp_ref: '83003339'
nrhp_refs_all:
- '83003339'
name: Hoge Building
state: washington
county: King
county_slug: king
city: Seattle
address: 705 2nd Ave.
gers_id: 3f2fe182-cdbc-40f0-ac80-829c51ac4203
status: finished
publishable: true
held_reason: null
lon: -122.3336854
lat: 47.60305
eave_height_m: 60.0
total_height_m: 62.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003339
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

# 83003339 — Hoge Building

705 2nd Ave., Seattle, King County, Washington.

Status **finished**. GERS `3f2fe182-cdbc-40f0-ac80-829c51ac4203`. Anchor (footprint vertex-mean) [-122.3336854, 47.60305]. Eave 60.0 m, total 62.9 m.

## Evidence

S7: 18-story tan brick/terra-cotta tower, 3-story base Corinthian pilasters, attic+crown 4 stories terra cotta; Photo p1 viewed.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Ornament simplified belt/cornice.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
