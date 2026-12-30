---
nrhp_ref: '91001439'
nrhp_refs_all:
- '91001439'
name: First Day Advent Christian Church
state: washington
county: Klickitat
county_slug: klickitat
city: Maryhill
address: Jct. of Maryhill Hwy. and Stonehenge Ave.
gers_id: ac6e81f1-6b0b-41c9-9b62-b75b8b3d1b41
status: finished
publishable: true
held_reason: null
lon: -120.8142915
lat: 45.6870947
eave_height_m: 3.0
total_height_m: 6.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001439
quality:
  verdict: finished
  score: 4.12
  mean: 4.12
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.98
    mean: 4.12
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/klickitat/index.yaml
---

# 91001439 — First Day Advent Christian Church

Jct. of Maryhill Hwy. and Stonehenge Ave., Maryhill, Klickitat County, Washington.

Status **finished**. GERS `ac6e81f1-6b0b-41c9-9b62-b75b8b3d1b41` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.8142915, 45.6870947. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Built in 1888, the First Day Advent Christian Church in Maryhill is a simple wood frame structure characterized by a vernacular Gothic Revival design and distinguished by arched openings and a front bell tower that culminates in a steeple. The church is a one story frame structure built on a rectangular plan. A plain architrave underscores the juncture of the roof and the walls. The church is sheltered by a steeply pitched gable roof covered with wood shingles. The eaves of the roof are enclosed with boxed cornices which overhang the walls.
- Specified form: 1 stories, gable_x roof, brick walls, eave 3.0 m, peak 6.25 m, features ['tower', 'steeple', 'chimney', 'arch', 'special'].
- Footprint local 14.7x9.8 m, area 143 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 4.0, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, rose window; regression-checked regular openings. Re-judge mean 4.12.

Verdict: PASS (mean 4.12, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
