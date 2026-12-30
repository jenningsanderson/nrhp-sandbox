---
nrhp_ref: 05000248
nrhp_refs_all:
- 05000248
name: Robinwood Aparments
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 209-223 West Ninth Ave.
gers_id: 260ff79c-566c-4084-898e-63047f439ce5
status: finished
publishable: true
held_reason: null
lon: -117.4155492
lat: 47.6490339
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000248
quality:
  verdict: finished
  score: 4.09
  mean: 4.09
  footprint_fit: 4.96
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.96
    mean: 4.09
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 05000248 — Robinwood Aparments

209-223 West Ninth Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `260ff79c-566c-4084-898e-63047f439ce5` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4155492, 47.6490339. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET ROBINWOOD APARTMENTS SPOKANE. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark V in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Property is associated with events that have ARCHITECTURE made a significant contribution to the broad patterns of our history. ___ B Property is associated with the lives of persons significant in our past. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1939 and distinguishable entity whose components lack individual distinction. ___ D Property has yielded, or is likely to yield, i
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['porch', 'chimney', 'storefront'].
- Footprint local 77.3x37.2 m, area 2851 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.97, footprint 4.96.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.09.

Verdict: PASS (mean 4.09, footprint fit 4.96); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
