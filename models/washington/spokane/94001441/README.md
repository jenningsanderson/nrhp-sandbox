---
nrhp_ref: '94001441'
nrhp_refs_all:
- '94001441'
name: Schade Brewery
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: E. 528 Trent Ave.
gers_id: 08db0c90-021d-43b5-bfff-0a2d6bb8d78e
status: finished
publishable: true
held_reason: null
lon: -117.402214
lat: 47.6606771
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001441
quality:
  verdict: finished
  score: 3.96
  mean: 3.96
  footprint_fit: 4.6
  scores:
    massing: 3.8
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.6
    mean: 3.96
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 94001441 — Schade Brewery

E. 528 Trent Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `08db0c90-021d-43b5-bfff-0a2d6bb8d78e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4022140, 47.6606771. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) USOI/NPS NRHP Registration Form Property Name Schade Brewery County and State Spokane Washington_______________ Page _3_ _X_ A Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. _X_ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information important in prehistory or history. Criteria Considerations (Mark "x" in all the boxes that apply.) __ A owned by a religious institution or used 
- Specified form: 3 stories, gable_y roof, brick walls, eave 10.2 m, peak 14.4 m, features ['tower', 'storefront', 'arch'].
- Footprint local 56.1x37.5 m, area 1896 m2, bbox fill 0.90.

## Stages / judge summary
1. Footprint lock + massing (gable_y roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, storefront.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.84, footprint 4.6.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.96.

Verdict: PASS (mean 3.96, footprint fit 4.6); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
