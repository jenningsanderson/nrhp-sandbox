---
nrhp_ref: '71000872'
nrhp_refs_all:
- '71000872'
name: Building No. 105, Boeing Airplane Company
state: washington
county: King
county_slug: king
city: Seattle
address: Purcell Ave.
gers_id: 3419ebc8-0048-4181-99f3-b8a4120df29f
status: finished
publishable: true
held_reason: null
lon: -122.2964091
lat: 47.5183937
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000872.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000872.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000872
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Red-barn gable form from S7 dims; matched polygon campus-merged,
    footprint fit low, ships noted.
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 2.0
  mean: 2.9
  review_status: same-agent critical judge; independent review pending
  judge_summary: Red-barn gable form from S7 dims; matched polygon campus-merged,
    footprint fit low, ships noted.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 71000872 — Building No. 105, Boeing Airplane Company

Purcell Ave., Seattle, King County, Washington.

Status **finished**. GERS `3419ebc8-0048-4181-99f3-b8a4120df29f`. Anchor (footprint vertex-mean) [-122.2964091, 47.5183937]. Eave 7.6 m, total 11.2 m.

## Evidence

S7: 2-story balloon-frame, gable tarred-felt roof, 60x140ft plan + 40ft 1-story wing, milled siding barn red ("red barn"), bands of 12-light sash; Photos south/east elevations viewed.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

FOOTPRINT MISMATCH MAJOR: matched polygon 269x116m is museum campus, not 18x43m barn; evidence form centred on anchor, footprint fit low/held. Wing removed in relocation, omitted.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.0, materials 3.0, footprint fit 2.0, mean 2.9. Red-barn gable form from S7 dims; matched polygon campus-merged, footprint fit low, ships noted.

Largest fix: Rematch to true barn footprint when Overture splits campus polygon.
