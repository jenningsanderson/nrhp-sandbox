---
nrhp_ref: '99000405'
nrhp_refs_all:
- '99000405'
name: Camlin Hotel
state: washington
county: King
county_slug: king
city: Seattle
address: 1619 Ninth St.
gers_id: a56c1e67-5091-4d0b-9868-3fe826df0fd5
status: finished
publishable: true
held_reason: null
lon: -122.333516
lat: 47.6107337
eave_height_m: 36.5
total_height_m: 40.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000405
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 11-story Tudor hotel form; matched GERS is Sheraton-scale polygon,
    footprint fit low, ships noted.
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 2.0
  mean: 3.1
  review_status: same-agent critical judge; independent review pending
  judge_summary: 11-story Tudor hotel form; matched GERS is Sheraton-scale polygon,
    footprint fit low, ships noted.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 99000405 — Camlin Hotel

1619 Ninth St., Seattle, King County, Washington.

Status **finished**. GERS `a56c1e67-5091-4d0b-9868-3fe826df0fd5`. Anchor (footprint vertex-mean) [-122.333516, 47.6107337]. Eave 36.5 m, total 40.5 m.

## Evidence

S7: 11-story Tudor Revival T-plan, brick veneer front/painted concrete sides, terra-cotta base, 7 bays, arcaded balconies 2nd floor, 10th-floor clerestory-like top, 4 terra-cotta spires above parapet; Photo small view viewed.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

FOOTPRINT MISMATCH MAJOR: matched polygon is Sheraton block 106x80m/h112m, not Camlin; evidence-dimension form centred, held for footprint fit. T-plan simplified to rectangle.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. 11-story Tudor hotel form; matched GERS is Sheraton-scale polygon, footprint fit low, ships noted.

Largest fix: Rematch/split footprint; enlarge terra-cotta spires.
