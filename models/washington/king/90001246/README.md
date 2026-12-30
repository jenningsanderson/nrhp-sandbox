---
nrhp_ref: '90001246'
nrhp_refs_all:
- '90001246'
name: Chase, Dr. Reuben, House
state: washington
county: King
county_slug: king
city: Bothell
address: 17819 113th Ave. NE
gers_id: 591d143c-88f8-49bb-a90a-0d2a1dbd4207
status: finished
publishable: true
held_reason: null
lon: -122.1900751
lat: 47.7573072
eave_height_m: 5.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001246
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
    features: 3.5
    materials: 3.5
    footprint: 3.5
  mean: 3.5
  review_status: same-agent critical judge; independent review pending
  judge_summary: Gable-front-and-wing Victorian with porch/chimney reads well.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 90001246 — Chase, Dr. Reuben, House

17819 113th Ave. NE, Bothell, King County, Washington.

Status **finished**. GERS `591d143c-88f8-49bb-a90a-0d2a1dbd4207`. Anchor (footprint vertex-mean) [-122.1900751, 47.7573072]. Eave 5.4 m, total 8.2 m.

## Evidence

S7: 1.5-story Victorian gable-front-and-wing T-plan, frame drop siding, wood-shingle gable roofs, front wing 14x20ft, side wing 20x14ft, shed porch posts+knee braces, box bay, gabled dormers, brick chimney; Photo front (east) viewed.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Wing geometry approximated in local frame; bargeboard volutes omitted.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.5. Gable-front-and-wing Victorian with porch/chimney reads well.

Largest fix: Box bay/dormer detail.
