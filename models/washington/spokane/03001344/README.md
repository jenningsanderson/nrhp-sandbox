---
nrhp_ref: '03001344'
nrhp_refs_all:
- '03001344'
name: Williams, James and Corinne, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1225 W. 19th Ave.
gers_id: a8a4278c-65af-4223-bb17-84a7c6f27443
status: finished
publishable: true
held_reason: null
lon: -117.4305954
lat: 47.6372406
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001344
quality:
  verdict: finished
  score: 3.95
  mean: 3.95
  footprint_fit: 4.02
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.02
    mean: 3.95
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 03001344 — Williams, James and Corinne, House

1225 W. 19th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `a8a4278c-65af-4223-bb17-84a7c6f27443` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4305954, 47.6372406. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet SPOKANE COUNTY, WASHINGTON 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE_____ __ A Property Is associated with events that have made a significant contribution to the broad patterns of our history. B Property is associated with the lives of persons significant in our past. _x_ C Property embodies the distinctive Period of Significance characteristics of a type, period, or ___1911- 1944____ method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual Signific
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'balcony', 'columns'].
- Footprint local 25.6x17.4 m, area 337 m2, bbox fill 0.75.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.83, footprint 4.02.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.95.

Verdict: PASS (mean 3.95, footprint fit 4.02); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
