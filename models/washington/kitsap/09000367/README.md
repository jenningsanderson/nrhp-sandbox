---
nrhp_ref: 09000367
nrhp_refs_all:
- 09000367
name: Coder-Coleman House
state: washington
county: Kitsap
county_slug: kitsap
city: Bremerton
address: 904 Highland Ave.
gers_id: e7c68393-0c80-493b-a392-a580537533b4
status: finished
publishable: true
held_reason: null
lon: -122.624516
lat: 47.5696316
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000367
quality:
  verdict: finished
  score: 4.12
  mean: 4.12
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 5.0
    mean: 4.12
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kitsap/index.yaml
---

# 09000367 — Coder-Coleman House

904 Highland Ave., Bremerton, Kitsap County, Washington.

Status **finished**. GERS `e7c68393-0c80-493b-a392-a580537533b4` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.6245160, 47.5696316. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property) SEE CONTINUATION SHEET Coder-Coleman House Kitsap County, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Architecture A Property is associated with events that have made a significant contribution to the broad patterns of our history. ___ B Property is associated with the lives of persons significant in our past. x C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1916 and distinguishable entity whose components lack individual distinction. __ D Property has yielded,
- Specified form: 1 stories, gable_x roof, clapboard walls, eave 3.6 m, peak 7.0 m, features ['porch', 'dormers', 'chimney', 'columns'].
- Footprint local 16.5x11.9 m, area 196 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, dormers, chimney. Judge (same-agent) scores mean 4.0, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.12.

Verdict: PASS (mean 4.12, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
