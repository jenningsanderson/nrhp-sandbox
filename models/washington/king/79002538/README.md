---
nrhp_ref: '79002538'
nrhp_refs_all:
- '79002538'
name: Olympic Hotel
state: washington
county: King
county_slug: king
city: Seattle
address: 1200--1220 4th Ave.
gers_id: 0ef72066-4373-463d-8f82-6c2a05595fe5
status: finished
publishable: true
held_reason: null
lon: -122.3340033
lat: 47.6081461
eave_height_m: 46.0
total_height_m: 52.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002538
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
  judge_summary: 'Render/bounds vs photo/text: identity reads, detail simplified in
    gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 79002538 — Olympic Hotel

1200--1220 4th Ave., Seattle, King County, Washington.

Status **finished**. GERS `0ef72066-4373-463d-8f82-6c2a05595fe5`. Anchor (footprint vertex-mean) [-122.3340033, 47.6081461]. Eave 46.0 m, total 52.0 m.

## Evidence

S7: modified Italian Renaissance George B Post, 12 stories penthouse/elevator housing, granite base rusticated ashlar terra-cotta buff brick all elevations; Photo p1 viewed arched base windows canopy. Footprint Fairmont Olympic Hotel.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Penthouse/courtyard simplified; render skipped large if >900KB.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render/bounds vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
