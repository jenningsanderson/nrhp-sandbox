---
nrhp_ref: 05000924
nrhp_refs_all:
- 05000924
name: Spokane Sash and Door Company Flats
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1302-1312 W Broadway Ave.
gers_id: d32b0b92-d34b-4419-aa59-bd58b6d81aa1
status: finished
publishable: true
held_reason: null
lon: -117.4315663
lat: 47.6645797
eave_height_m: 7.5
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000924
quality:
  verdict: finished
  score: 3.98
  mean: 3.98
  footprint_fit: 4.26
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.26
    mean: 3.98
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 05000924 — Spokane Sash and Door Company Flats

1302-1312 W Broadway Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `d32b0b92-d34b-4419-aa59-bd58b6d81aa1` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4315663, 47.6645797. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET SPOKANE SASH & DOOR COMPANY FLATS SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1909-1944 and distinguishable entity whose components lack individual distinction. __ D Pro
- Specified form: 2.5 stories, gable_x roof, brick walls, eave 7.5 m, peak 11.7 m, features ['porch', 'dormers', 'chimney', 'storefront'].
- Footprint local 19.2x37.1 m, area 581 m2, bbox fill 0.81.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: brick texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.86, footprint 4.26.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.98.

Verdict: PASS (mean 3.98, footprint fit 4.26); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
