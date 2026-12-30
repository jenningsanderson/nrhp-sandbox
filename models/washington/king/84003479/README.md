---
nrhp_ref: '84003479'
nrhp_refs_all:
- '84003479'
name: Church of the Blessed Sacrament, Priory, and School
state: washington
county: King
county_slug: king
city: Seattle
address: 5040-5041 9th Ave., NE
gers_id: f5cec89f-ddb0-4c0a-8e8d-e4461f56b197
status: finished
publishable: true
held_reason: null
lon: -122.3190642
lat: 47.6664123
eave_height_m: 13.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003479
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  scores:
    massing: 4.0
    openings: 3.5
    features: 4.0
    materials: 3.5
    footprint: 3.5
  mean: 3.7
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 84003479 — Church of the Blessed Sacrament, Priory, and School

5040-5041 9th Ave., NE, Seattle, King County, Washington.

Status **finished**. GERS `f5cec89f-ddb0-4c0a-8e8d-e4461f56b197`. Anchor (footprint vertex-mean) [-122.3190642, 47.6664123]. Eave 13.0 m, total 18.0 m.

## Evidence

S7: Late Gothic Revival concrete/brick, sandstone trim, long nave+aisles, transepts, chancel, single 182ft tower S of east facade with octagonal copper spire, twin lancet belfry; Photo p1 viewed: spire over houses. Priory/school in complex not modelled (matched building only).

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Priory and school excluded; buttresses/tracery simplified.

## Judge / review summary

Scores massing 4.0, openings 3.5, features 4.0, materials 3.5, footprint fit 3.5, mean 3.7. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
