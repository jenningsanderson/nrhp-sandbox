---
nrhp_ref: '97001672'
nrhp_refs_all:
- '97001672'
name: Dearborn, Henry H., House
state: washington
county: King
county_slug: king
city: Seattle
address: 1117 Minor Ave.
gers_id: 0ab10fe1-455f-4a22-860b-7890168b2326
status: finished
publishable: true
held_reason: null
lon: -122.3254429
lat: 47.6108715
eave_height_m: 8.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001672.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001672.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001672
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
    features: 3.5
    materials: 3.5
    footprint: 4.0
  mean: 3.5
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 97001672 — Dearborn, Henry H., House

1117 Minor Ave., Seattle, King County, Washington.

Status **finished**. GERS `0ab10fe1-455f-4a22-860b-7890168b2326`. Anchor (footprint vertex-mean) [-122.3254429, 47.6108715]. Eave 8.5 m, total 11.5 m.

## Evidence

S7: 2.5 stories+basement, stucco walls, enclosed verandah around east, rectangular plan; Photo p1 viewed: stucco house, wide-eaved hip roof, dormers, chimney, curved verandah corner.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Verandah curve squared; dormers simplified.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 4.0, mean 3.5. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
