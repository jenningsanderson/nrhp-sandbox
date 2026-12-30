---
nrhp_ref: '82004269'
nrhp_refs_all:
- '82004269'
name: South Bend Carnegie Public Library
state: washington
county: Pacific
county_slug: pacific
city: South Bend
address: W. 1st and Pacific Sts.
gers_id: d94a738d-457d-40ad-966b-6195beef3d9f
status: finished
publishable: true
held_reason: null
lon: -123.8142093
lat: 46.6664052
eave_height_m: 3.0
total_height_m: 5.61
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004269.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004269.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004269
quality:
  verdict: finished
  score: 4.04
  mean: 4.04
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.98
    mean: 4.04
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 82004269 — South Bend Carnegie Public Library

W. 1st and Pacific Sts., South Bend, Pacific County, Washington.

Status **finished**. GERS `d94a738d-457d-40ad-966b-6195beef3d9f` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -123.8142093, 46.6664052. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: It is a rectangular stucco building with a hip roof of composition shingles. Fenestration consists of sets of four casement windows, each with three long panes. History The South Bend library was established in 1907, and the city was promised a Carnegie grant of $10,000 in January of 1908.
- Specified form: 1 stories, hip roof, stucco walls, eave 3.0 m, peak 5.61 m, features ['columns'].
- Footprint local 13.5x8.0 m, area 108 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: stucco texture, foundation, cornice. Judge (same-agent) scores mean 3.92, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.04.

Verdict: PASS (mean 4.04, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
