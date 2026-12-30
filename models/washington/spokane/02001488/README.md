---
nrhp_ref: 02001488
nrhp_refs_all:
- 02001488
name: Ralston, John and Mary, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 2421 W. Mission Ave.
gers_id: 233a1a99-3d64-4951-80a6-6051ef3bb76e
status: finished
publishable: true
held_reason: null
lon: -117.4481429
lat: 47.6714047
eave_height_m: 8.1
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001488.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001488.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001488
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 4.61
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.61
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 02001488 — Ralston, John and Mary, House

2421 W. Mission Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `233a1a99-3d64-4951-80a6-6051ef3bb76e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4481429, 47.6714047. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet JOHN & MARY RALSTON HOUSE SPOKANE COUNTY, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ENGINEERING __ A Property is associated with events that TRANSPORTATION______ have made a significant contribution to "COMMUNITY DEVELOPMENT & the broad patterns of our history. PLANNING X _ B Property is associated with the lives of persons significant in our past. Significant Dates 1900 D Property has yielded, or is likely to yield information important in prehistory or history. RALSTON (Architect) __ E a reconstructed building, object, or ———— structure. ———— __ F a commemorative property. __G les
- Specified form: 2.5 stories, gable_x roof, stucco walls, eave 8.1 m, peak 11.5 m, features ['porch', 'dormers', 'balcony', 'bay_window'].
- Footprint local 17.3x12.5 m, area 195 m2, bbox fill 0.90.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers. Judge (same-agent) scores mean 3.93, footprint 4.61.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 4.61); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
