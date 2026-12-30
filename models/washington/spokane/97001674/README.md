---
nrhp_ref: '97001674'
nrhp_refs_all:
- '97001674'
name: Seehorn--Lang Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 151-165 S. Lincoln St.
gers_id: f8cbf81f-4192-4e40-9a78-abcd0575614c
status: finished
publishable: true
held_reason: null
lon: -117.4247314
lat: 47.655192
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001674.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001674.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001674
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 5.0
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 97001674 — Seehorn--Lang Building

151-165 S. Lincoln St., Spokane, Spokane County, Washington.

Status **finished**. GERS `f8cbf81f-4192-4e40-9a78-abcd0575614c` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4247314, 47.6551920. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) .qg>p>hr>rn-T.ang Kni Id ing .-) IJl 1 rx <-i i Name of. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing.) Commerce 51 A Property is associated with events that have made a significant contribution to the broad patterns of our history. Architecture D B Property is associated with the lives of persons significant in our past. (^ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack Period of Significance individual distinction. 18
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['storefront'].
- Footprint local 40.7x15.4 m, area 626 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.93, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
