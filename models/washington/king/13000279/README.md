---
nrhp_ref: '13000279'
nrhp_refs_all:
- '13000279'
name: Chiarelli, James and Pat, House
state: washington
county: King
county_slug: king
city: Seattle
address: 843 NE. 100th St.
gers_id: 851d7983-b71b-4752-b8ab-7b1a45fca7b8
status: finished
publishable: true
held_reason: null
lon: -122.319878
lat: 47.702951
eave_height_m: 3.6
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000279
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 4.0
  mean: 3.4
  review_status: same-agent critical judge; independent review pending
  judge_summary: Text-only; single-story shed-roof house, roof reads oversize in render.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 13000279 — Chiarelli, James and Pat, House

843 NE. 100th St., Seattle, King County, Washington.

Status **finished**. GERS `851d7983-b71b-4752-b8ab-7b1a45fca7b8`. Anchor (footprint vertex-mean) [-122.319878, 47.702951]. Eave 3.6 m, total 4.6 m.

## Evidence

S7: single-story shed-roof L-shaped house, concrete-block foundation, horizontal board cladding, large rectangular windows, wide overhanging eaves, brick chimney/fireplace wall west, carport. Photos not digitized — text-only.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Photos not digitized; L-plan/carport simplified to footprint rectangle; cantilever not modelled.

## Judge / review summary

Scores massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 4.0, mean 3.4. Text-only; single-story shed-roof house, roof reads oversize in render.

Largest fix: Reduce roof overhang/pitch to text proportions.
