---
nrhp_ref: '92001592'
nrhp_refs_all:
- '92001592'
name: Loon Lake School
state: washington
county: Stevens
county_slug: stevens
city: Loon Lake
address: 4000 Colville Rd.
gers_id: bad6598c-39b9-4c67-8431-920a7f31bc43
status: finished
publishable: true
held_reason: null
lon: -117.6315581
lat: 48.0632248
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001592
quality:
  verdict: finished
  score: 3.85
  mean: 3.85
  footprint_fit: 3.61
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 3.61
    mean: 3.85
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/stevens/index.yaml
---

# 92001592 — Loon Lake School

4000 Colville Rd., Loon Lake, Stevens County, Washington.

Status **finished**. GERS `bad6598c-39b9-4c67-8431-920a7f31bc43` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.6315581, 48.0632248. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Oriented with its facade to the south, the Loon Lake school is a one story building with daylight basement of unreinforced masonry construction. It is surmounted by a pitched, gable-ended roof covered with composition shingles; the gable ends of the roof are clipped, a feature often associated with the contemporaneous Bungalow residential style. The gables are wood-shingled from their peaks down to a line coincident with the eve line on the front and rear elevations. The facade features a gabled, projecting split-level entry centrally located. A pitched roof and clipped gable on the entry echo the roof treatment of the building's main body.
- Specified form: 1 stories, hip roof, brick walls, eave 3.0 m, peak 7.2 m, features ['porch', 'cupola', 'chimney', 'arch'].
- Footprint local 18.5x20.7 m, area 250 m2, bbox fill 0.65.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.73, footprint 3.61.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.85.

Verdict: PASS (mean 3.85, footprint fit 3.61); ships with quality noted.

## Gaps
- Footprint fill 0.65 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
