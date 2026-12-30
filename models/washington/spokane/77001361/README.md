---
nrhp_ref: '77001361'
nrhp_refs_all:
- '77001361'
name: Empire State Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 901 Riverside St.
gers_id: bb9f18c4-827d-431f-9120-065f4c812559
status: finished
publishable: true
held_reason: null
lon: -117.4254362
lat: 47.6576875
eave_height_m: 23.8
total_height_m: 24.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001361
quality:
  verdict: finished
  score: 4.04
  mean: 4.04
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.98
    mean: 4.04
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 77001361 — Empire State Building

W. 901 Riverside St., Spokane, Spokane County, Washington.

Status **finished**. GERS `bb9f18c4-827d-431f-9120-065f4c812559` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4254362, 47.6576875. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Located at 901-905 West Riverside, the six-story Great Western Building is linked to one of the most historic architectural groupings in the city. The last building on the block is the Review Building (National Register), which with its massive red brick tower dominates the Riverside streetscape. Facing the Great Western Building across Riverside is the three-story Neo-classical Revival Post Office of 1908. Across Lincoln to the southeast is the historic Germond Block (1889). It consists of a structural steel framework with exterior brick facings.
- Specified form: 7 stories, flat roof, brick walls, eave 23.8 m, peak 24.3 m, features ['tower'].
- Footprint local 30.7x26.3 m, area 801 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 7 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.92, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.04.

Verdict: PASS (mean 4.04, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
