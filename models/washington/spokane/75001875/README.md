---
nrhp_ref: '75001875'
nrhp_refs_all:
- '75001875'
name: Review Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: SE corner, Riverside Ave. and Monroe St.
gers_id: c026bece-9d85-4a1e-9eb2-55549af36a56
status: finished
publishable: true
held_reason: null
lon: -117.4261212
lat: 47.6577915
eave_height_m: 30.6
total_height_m: 34.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001875
quality:
  verdict: finished
  score: 3.94
  mean: 3.94
  footprint_fit: 3.97
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 3.97
    mean: 3.94
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 75001875 — Review Building

SE corner, Riverside Ave. and Monroe St., Spokane, Spokane County, Washington.

Status **finished**. GERS `c026bece-9d85-4a1e-9eb2-55549af36a56` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4261212, 47.6577915. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: , (if known) PHYSICAL APPEARANCE Completed in 1891, the Review Building is a six story brick and terra cotta bearing wall structure measuring 68 by 137 feet. The building rises directly from the sidewalk to its full heig^h, conforming to the concave frontage along its narrower Riverside facade. The Review Building is an ecletic Romanesque design with arcaded facades and such features as a corner tower reportedly intended */» to resemble a minaret. This tower seems to rise from the ground at the intersection of the two streets as suggested by the rounded corner of the building at this point. Above the upper stories the tower continues with the same radius of curvature although partially engaged to a shorter rectangular tower that serves as a buttress behind it.
- Specified form: 9 stories, gable_x roof, brick walls, eave 30.6 m, peak 34.8 m, features ['tower', 'steeple', 'dormers', 'arch', 'columns'].
- Footprint local 42.0x61.1 m, area 1904 m2, bbox fill 0.74.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 9 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.82, footprint 3.97.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.94.

Verdict: PASS (mean 3.94, footprint fit 3.97); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
