---
nrhp_ref: '78002758'
nrhp_refs_all:
- '78002758'
name: Point No Point Light Station
state: washington
county: Kitsap
county_slug: kitsap
city: Hansville
address: E of Hansville
gers_id: c3886462-21be-4d9d-8e64-764863ae37a9
status: finished
publishable: true
held_reason: null
lon: -122.5267738
lat: 47.9121817
eave_height_m: 6.0
total_height_m: 8.83
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002758
quality:
  verdict: finished
  score: 3.97
  mean: 3.97
  footprint_fit: 4.6
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.6
    mean: 3.97
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kitsap/index.yaml
---

# 78002758 — Point No Point Light Station

E of Hansville, Hansville, Kitsap County, Washington.

Status **finished**. GERS `c3886462-21be-4d9d-8e64-764863ae37a9` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.5267738, 47.9121817. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE The brick masonry light structure consists of three joined elements: a rectangular fog signal house (50 feet by 18.1 feet), a square tower (10 feet on a side) and a rectangular office (12 feet by 10 feet). The tower joins on the west side and rises to a height of 28,5 feet. The office, lying west of the tower, consists of one room with painted brick walls and exposed chamfered rafters. It is covered with a wood shingled A roof with decorative woodwork in the gable. Color Scheme: Grey: base Dark Green: woodwork, railings, lantern White: walls Red: roof Metallic Aluminum: ball ventilator atop lantern Light Characteristics: 3 flashes on 10 sec period 0.1 sec flash 1.9 sec ecclipse 0.1 sec flash 1.9 sec ecclipse 0.1 sec flash 5.9 sec Light List #2284 Height of focal plane above sea level: 27 feet Range of light: 19 miles Light Specs: 40,000 candlepower electric
- Specified form: 2 stories, gable_x roof, brick walls, eave 6.0 m, peak 8.83 m, features ['tower', 'special'].
- Footprint local 11.5x6.3 m, area 65 m2, bbox fill 0.90.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.85, footprint 4.6.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.97.

Verdict: PASS (mean 3.97, footprint fit 4.6); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
