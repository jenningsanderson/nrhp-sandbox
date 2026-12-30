---
nrhp_ref: '92001289'
nrhp_refs_all:
- '92001289'
name: Grace Baptist Church
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1527 W. Mallon St.
gers_id: e8133649-5b37-47b2-acf1-c682176ac92e
status: finished
publishable: true
held_reason: null
lon: -117.4352136
lat: 47.6649602
eave_height_m: 3.0
total_height_m: 7.97
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001289
quality:
  verdict: finished
  score: 3.91
  mean: 3.91
  footprint_fit: 3.91
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 3.91
    mean: 3.91
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 92001289 — Grace Baptist Church

1527 W. Mallon St., Spokane, Spokane County, Washington.

Status **finished**. GERS `e8133649-5b37-47b2-acf1-c682176ac92e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4352136, 47.6649602. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Constructed between 1905 and 1911, Grace Baptist Church is an imposing masonry structure built of buff brick and reflecting the English Gothic Revival style. The building is characterized by arched openings, brick buttresses, roofline crenelation, a large Tudor arched window in the front facing gable, and an interior auditorium enriched with stained glass anci panelled stained wood. Exterior: Grace Baptist Church is built on a rectangular plan measuring 75 feet across the north facade and south rear elevation and 90 feet on the sides, dimensions that reflect the large central sanctuary that dominates the interior. The church is faced in buff colored brick, rests on a stone foundation and rises to a gabled roof. Ihe main sanctuary is expressed on the exterior with a projecting gable that is lighted by a massive stained glass window set within a Tudor arch.
- Specified form: 1 stories, gable_x roof, brick walls, eave 3.0 m, peak 7.97 m, features ['tower', 'balcony', 'arch', 'columns', 'special'].
- Footprint local 33.5x31.6 m, area 770 m2, bbox fill 0.73.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.79, footprint 3.91.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, rose window; regression-checked regular openings. Re-judge mean 3.91.

Verdict: PASS (mean 3.91, footprint fit 3.91); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
