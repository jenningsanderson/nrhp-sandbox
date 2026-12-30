---
nrhp_ref: '81000588'
nrhp_refs_all:
- '81000588'
name: Bonaparte Mountain Cabin
state: washington
county: Okanogan
county_slug: okanogan
city: Tonasket
address: E of Tonasket in Okanogan National Forest
gers_id: f521a665-4423-4898-aa5f-dce6326d7355
status: finished
publishable: true
held_reason: null
lon: -119.1222252
lat: 48.7853497
eave_height_m: 10.2
total_height_m: 12.04
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000588
quality:
  verdict: finished
  score: 4.02
  mean: 4.02
  footprint_fit: 4.99
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.5
    materials: 3.7
    footprint: 4.99
    mean: 4.02
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/okanogan/index.yaml
---

# 81000588 — Bonaparte Mountain Cabin

E of Tonasket in Okanogan National Forest, Tonasket, Okanogan County, Washington.

Status **finished**. GERS `f521a665-4423-4898-aa5f-dce6326d7355` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -119.1222252, 48.7853497. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The site is in Sections 13 and 14, Township 38 North, Range 29 East on the U.S.G.S Mt. Measuring twelve feet by twelve feet, the Bonparte Mountain Cabin is pyramidal in shape, ta'pering at an angle of approximately fifteen degrees to a low hipped roof. Although as built, the roof material was a heavy corrugated steel, possibly salvaged from an abandoned mine building, no lightning protection was devised. Mortar chinking ensured the structure's weatherproof qualities. Six-light single sash windows on three elevations provided light and ventilation.
- Specified form: 3 stories, gable_x roof, log walls, eave 10.2 m, peak 12.04 m, features ['special'].
- Footprint local 3.5x3.3 m, area 11 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 3 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: log texture, foundation. Judge (same-agent) scores mean 3.9, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.02.

Verdict: PASS (mean 4.02, footprint fit 4.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
