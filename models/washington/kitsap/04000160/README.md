---
nrhp_ref: '04000160'
nrhp_refs_all:
- '04000160'
name: Shelbanks
state: washington
county: Kitsap
county_slug: kitsap
city: Bremerton
address: 1520 Shorewood Dr.
gers_id: e4a3bac7-d9ef-4d3e-a57b-b226779ac0fd
status: finished
publishable: true
held_reason: null
lon: -122.6832571
lat: 47.5755195
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000160
quality:
  verdict: finished
  score: 4.18
  mean: 4.18
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 5.0
    mean: 4.18
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kitsap/index.yaml
---

# 04000160 — Shelbanks

1520 Shorewood Dr., Bremerton, Kitsap County, Washington.

Status **finished**. GERS `e4a3bac7-d9ef-4d3e-a57b-b226779ac0fd` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.6832571, 47.5755195. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet SHELBANKS KITSAP COUNTY, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE __ A Property is associated with events that have made a significant contribution to the broad patterns of our history. B Property is associated with the lives of persons significant in our past. _X__ C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1906 -1930 method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual Significant Dates 
- Specified form: 1.5 stories, gable_x roof, brick walls, eave 4.5 m, peak 8.7 m, features ['porch', 'dome', 'dormers', 'chimney', 'storefront', 'columns'].
- Footprint local 17.7x10.7 m, area 190 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: brick texture, foundation, dormers, chimney. Judge (same-agent) scores mean 4.06, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.18.

Verdict: PASS (mean 4.18, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
