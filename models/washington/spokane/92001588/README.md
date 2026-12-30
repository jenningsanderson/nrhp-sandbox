---
nrhp_ref: '92001588'
nrhp_refs_all:
- '92001588'
name: Eldridge Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1319--1325 W. First Ave.
gers_id: 3bfdf8cd-dbb9-4f99-b15e-7890c480cd69
status: finished
publishable: true
held_reason: null
lon: -117.4320765
lat: 47.6561982
eave_height_m: 9.18
total_height_m: 9.68
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001588
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 5.0
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 92001588 — Eldridge Building

1319--1325 W. First Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `3bfdf8cd-dbb9-4f99-b15e-7890c480cd69` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4320765, 47.6561982. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) Name of Property County and State 8. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing.) COMMERCE 0 A Property is associated with events that have made ARCHITECTURE a significant contribution to the broad patterns of our history. S C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack Period of Significance individual distinction. 1925-1936 D D Property has yielded, or is likely to yield, information important in prehistory or hist
- Specified form: 3 stories, flat roof, brick walls, eave 9.18 m, peak 9.68 m, features ['storefront', 'columns'].
- Footprint local 46.9x29.8 m, area 1397 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.95, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
