---
nrhp_ref: '77001348'
nrhp_refs_all:
- '77001348'
name: Pacific County Courthouse
state: washington
county: Pacific
county_slug: pacific
city: South Bend
address: Cowlitz and Vine Sts.
gers_id: 5b6a6405-f0d3-41ee-bec6-9e261d83c5bf
status: finished
publishable: true
held_reason: null
lon: -123.8103633
lat: 46.6624459
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001348
quality:
  verdict: finished
  score: 4.12
  mean: 4.12
  footprint_fit: 4.99
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.99
    mean: 4.12
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 77001348 — Pacific County Courthouse

Cowlitz and Vine Sts., South Bend, Pacific County, Washington.

Status **finished**. GERS `5b6a6405-f0d3-41ee-bec6-9e261d83c5bf` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -123.8103633, 46.6624459. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Forested slopes rise sharply to the rear and to the west of the courthouse complex, defining the perimeters of the site* Directly behind the courthouse is a two-story concrete jail house with a hipped roof, constructed c. 1925. Immediately west of the jail house is a small cement block residence, constructed in post-World War II years for use by the jailer and matron. Early in the project, specifications were prepared for a "fireproof" courthouse of two stories, measuring 80 feet by 120 feet. The structure was built by the Northwest Bridge Works Company of Portland, Oregon, under the architectural direction of C. Basically rectangular in plan, the two-story reinforced concrete structure rests on a partial daylight basement.
- Specified form: 2 stories, hip roof, stucco walls, eave 6.0 m, peak 10.2 m, features ['dome', 'balcony', 'arch', 'columns', 'special'].
- Footprint local 38.1x25.6 m, area 974 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: stucco texture, foundation, cornice. Judge (same-agent) scores mean 4.0, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.12.

Verdict: PASS (mean 4.12, footprint fit 4.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
