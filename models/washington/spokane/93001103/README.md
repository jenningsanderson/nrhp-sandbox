---
nrhp_ref: '93001103'
nrhp_refs_all:
- '93001103'
name: Commercial Block
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1111--1119 First Ave. W.
gers_id: 49dac80c-0e5a-4fdd-a3d2-07f47514d024
status: finished
publishable: true
held_reason: null
lon: -117.428846
lat: 47.6563055
eave_height_m: 9.0
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001103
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

# 93001103 — Commercial Block

1111--1119 First Ave. W., Spokane, Spokane County, Washington.

Status **finished**. GERS `49dac80c-0e5a-4fdd-a3d2-07f47514d024` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4288460, 47.6563055. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) Commercial Block Spokane County, WA Name of Property County and State 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing.) Community planning and development 13 A Property is associated with events that have made Social history____________ a significant contribution to the broad patterns of our history. D C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack Period of Significance individual distinction. 1906-1940s D D Property ha
- Specified form: 3 stories, flat roof, brick walls, eave 9.0 m, peak 9.5 m, features ['storefront'].
- Footprint local 31.0x30.6 m, area 948 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.93, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
