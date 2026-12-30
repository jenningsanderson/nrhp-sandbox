---
nrhp_ref: 01001287
nrhp_refs_all:
- 01001287
name: Fox Theater
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1005 W. Sprague Ave.
gers_id: ba723aa2-5d0c-476a-828e-b1562be438b7
status: finished
publishable: true
held_reason: null
lon: -117.4271275
lat: 47.6568622
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001287
quality:
  verdict: finished
  score: 4.15
  mean: 4.15
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 5.0
    mean: 4.15
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 01001287 — Fox Theater

1005 W. Sprague Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `ba723aa2-5d0c-476a-828e-b1562be438b7` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4271275, 47.6568622. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet FOX THEATER SPOKANE COUNTY WASHINGTON 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE _X_ A Property is associated with events that ENTERTAINMENT/RECREATION have made a significant contribution to the broad patterns of our history. X _ C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1931 method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual Significant Dates distinction. 1931 D Property has yielded, or is
- Specified form: 3 stories, flat roof, concrete walls, eave 10.2 m, peak 10.7 m, features ['tower', 'balcony', 'marquee', 'storefront', 'columns', 'special'].
- Footprint local 62.2x47.5 m, area 2957 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, marquee, storefront.
3. Materials + refinement: concrete texture, foundation, cornice. Judge (same-agent) scores mean 4.03, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.15.

Verdict: PASS (mean 4.15, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
