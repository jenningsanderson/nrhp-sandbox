---
nrhp_ref: '82004232'
nrhp_refs_all:
- '82004232'
name: Colonial Hotel
state: washington
county: King
county_slug: king
city: Seattle
address: 1119--1123 1st Ave.
gers_id: beb3d483-37c4-482b-a232-4a2b5b12b9dc
status: finished
publishable: true
held_reason: null
lon: -122.337706
lat: 47.6058467
eave_height_m: 23.5
total_height_m: 25.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004232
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
    footprint: 4.0
  mean: 3.5
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 82004232 — Colonial Hotel

1119--1123 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `beb3d483-37c4-482b-a232-4a2b5b12b9dc`. Anchor (footprint vertex-mean) [-122.337706, 47.6058467]. Eave 23.5 m, total 25.9 m.

## Evidence

S7: 4/7-story brick hotel on slope, 1901 Federal addition tan pressed brick+ivory terra cotta above belt course, segmental arched windows, Palladian centre, modillion cornice; Photo p1 viewed under scaffold: arched lower bays, regular upper floors.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Slope split-level simplified to full 7 stories; balconies omitted.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 4.0, mean 3.5. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
