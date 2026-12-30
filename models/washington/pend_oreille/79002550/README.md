---
nrhp_ref: '79002550'
nrhp_refs_all:
- '79002550'
name: Washington Hotel
state: washington
county: Pend Oreille
county_slug: pend_oreille
city: Metaline Falls
address: 5th and Washington St.
gers_id: cb81671c-d73e-4b5b-a663-46f0be8f53eb
status: finished
publishable: true
held_reason: null
lon: -117.3697479
lat: 48.8622555
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002550.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002550.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002550
quality:
  verdict: finished
  score: 4.06
  mean: 4.06
  footprint_fit: 4.99
  scores:
    massing: 3.8
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.99
    mean: 4.06
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pend_oreille/index.yaml
---

# 79002550 — Washington Hotel

5th and Washington St., Metaline Falls, Pend Oreille County, Washington.

Status **finished**. GERS `cb81671c-d73e-4b5b-a663-46f0be8f53eb` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3697479, 48.8622555. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The building is three stories tall, with the first and second stories built of locally- manufactured bricks on all elevations. The eaves rest on the top of the brick walls on the east and west sides of the structure. The gable roof extends out over the gable facades, which are stucco above the brick walls of the south and north ends. The roof is composition shingle and is interrupted on the west side of the ridge by a large side chimney and five dormers. There are four small dormers and a large one on the east side.
- Specified form: 3 stories, gable_y roof, stucco walls, eave 10.2 m, peak 14.4 m, features ['porch', 'dormers', 'chimney', 'balcony'].
- Footprint local 34.1x12.4 m, area 422 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_y roof, 3 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.94, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.06.

Verdict: PASS (mean 4.06, footprint fit 4.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
