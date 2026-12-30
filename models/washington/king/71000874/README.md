---
nrhp_ref: '71000874'
nrhp_refs_all:
- '71000874'
name: Fire Station No. 23
state: washington
county: King
county_slug: king
city: Seattle
address: 18th Ave. and Columbia St.
gers_id: cd9daa0d-c1e6-4f00-8ec5-87fb5920ceb2
status: finished
publishable: true
held_reason: null
lon: -122.308497
lat: 47.608809
eave_height_m: 8.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000874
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

# 71000874 — Fire Station No. 23

18th Ave. and Columbia St., Seattle, King County, Washington.

Status **finished**. GERS `cd9daa0d-c1e6-4f00-8ec5-87fb5920ceb2`. Anchor (footprint vertex-mean) [-122.308497, 47.608809]. Eave 8.0 m, total 10.5 m.

## Evidence

S7: red brick fire station, tall first story for trucks, 5-story hose tower above green tile hip roof; Photo p1 viewed: arched apparatus doors, hip roof, tower.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Apparatus doors as ground arches.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
