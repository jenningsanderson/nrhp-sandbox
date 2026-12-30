---
nrhp_ref: '79002549'
nrhp_refs_all:
- '79002549'
name: Larson, Lewis P., House
state: washington
county: Pend Oreille
county_slug: pend_oreille
city: Metaline Falls
address: 5th and Pend Oreille Blvd.
gers_id: fd0712e0-de55-4080-a2f4-063c74b008c3
status: finished
publishable: true
held_reason: null
lon: -117.3741306
lat: 48.8633201
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002549.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002549.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002549
quality:
  verdict: finished
  score: 4.09
  mean: 4.09
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.98
    mean: 4.09
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pend_oreille/index.yaml
---

# 79002549 — Larson, Lewis P., House

5th and Pend Oreille Blvd., Metaline Falls, Pend Oreille County, Washington.

Status **finished**. GERS `fd0712e0-de55-4080-a2f4-063c74b008c3` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3741306, 48.8633201. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The house, which has four levels, is built on the side of a cliff, and the principal entrances, both of which are in the south facade, are at the third level. The house has a gable roof, with the gable ends being on the east and west elevations. The south slope of the roof is broken by a pair of large dormers capped with a sweeping eyebrow roof line that joins the main roof near the gable ends. Each of the large dormer windows is arched in close conformity to the roofline, and each consists of three vertical segments with many small panes. There is stucco facing on that part of the dormer facade not occupied by the windows.
- Specified form: 2 stories, hip roof, stucco walls, eave 6.0 m, peak 9.4 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 16.5x12.0 m, area 197 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.97, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.09.

Verdict: PASS (mean 4.09, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
