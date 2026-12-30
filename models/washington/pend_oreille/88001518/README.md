---
nrhp_ref: '88001518'
nrhp_refs_all:
- '88001518'
name: Metaline Falls School
state: washington
county: Pend Oreille
county_slug: pend_oreille
city: Metaline Falls
address: 302 Park
gers_id: 44c8da85-652d-4307-8030-08a8d84c4f41
status: finished
publishable: true
held_reason: null
lon: -117.3749027
lat: 48.8609785
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001518
quality:
  verdict: finished
  score: 3.94
  mean: 3.94
  footprint_fit: 4.33
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.33
    mean: 3.94
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pend_oreille/index.yaml
---

# 88001518 — Metaline Falls School

302 Park, Metaline Falls, Pend Oreille County, Washington.

Status **finished**. GERS `44c8da85-652d-4307-8030-08a8d84c4f41` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3749027, 48.8609785. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Metaline Falls School is a well-preserved brick schoolhouse designed by the Spokane architectural firm of Cutter and Malmgren and constructed in 1912. Located on a two acre site at the edge of the city's residential district, on a bluff 150 feet above the Pend Oreille River, the school is a two-floor, 10-classroom structure distinguished by a Neoclassical facade. The Metaline Falls School is built on a modified T-plan, with a central gabled pavilion projecting from a perpendicular, hipped roof classroom wing. The entire structure rests on a concrete foundation and raised basement, with upper walls constructed of low-fired local red brick laid in a Flemish bond. The school is sheltered by a hipped and gabled roof sheathed in original double course wood shingles, exposed seven inches to weather.
- Specified form: 2 stories, gable_x roof, brick walls, eave 6.0 m, peak 10.2 m, features ['chimney', 'arch'].
- Footprint local 25.8x39.4 m, area 847 m2, bbox fill 0.83.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.82, footprint 4.33.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.94.

Verdict: PASS (mean 3.94, footprint fit 4.33); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
