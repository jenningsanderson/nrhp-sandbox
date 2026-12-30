---
nrhp_ref: '72001272'
nrhp_refs_all:
- '72001272'
name: Colman Building
state: washington
county: King
county_slug: king
city: Seattle
address: 811 1st Ave.
gers_id: 014910f4-f56a-4b68-aae2-e15ca2f34fb0
status: finished
publishable: true
held_reason: null
lon: -122.3356066
lat: 47.603505
eave_height_m: 24.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001272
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
    footprint: 3.0
  mean: 3.2
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 72001272 — Colman Building

811 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `014910f4-f56a-4b68-aae2-e15ca2f34fb0`. Anchor (footprint vertex-mean) [-122.3356066, 47.603505]. Eave 24.0 m, total 26.0 m.

## Evidence

S7 OCR poor: concrete+brick office building; Photo p1 viewed: 6-7 story brick commercial block, arched upper windows, storefront base, cornice, long street facade.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

OCR poor; bay count from photo.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 3.0, mean 3.2. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
