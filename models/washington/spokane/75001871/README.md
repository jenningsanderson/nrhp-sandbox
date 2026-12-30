---
nrhp_ref: '75001871'
nrhp_refs_all:
- '75001871'
name: Sutton Barn
state: washington
county: Spokane
county_slug: spokane
city: Cheney
address: 0.5 mi. SW of Cheney off U.S. 395
gers_id: 5a35dd0b-cdc5-4d43-b63a-1b0429c619ee
status: finished
publishable: true
held_reason: null
lon: -117.5885089
lat: 47.4859298
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001871
quality:
  verdict: finished
  score: 3.78
  mean: 3.78
  footprint_fit: 3.97
  scores:
    massing: 3.8
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 3.97
    mean: 3.78
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 75001871 — Sutton Barn

0.5 mi. SW of Cheney off U.S. 395, Cheney, Spokane County, Washington.

Status **finished**. GERS `5a35dd0b-cdc5-4d43-b63a-1b0429c619ee` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.5885089, 47.4859298. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: It is a large structure, over 90 feet in length and nearly 40 feet in height with an "L" shaped plan. The barn is of braced frame construction on a split fieldstone foundation. Board and batten walls and a composition shingle roof covering earlier cedar shingles complete the enclosure. Many of the rough sawn planks exceed 20 feet in length, and the battens are milled on both edges in an ogee pattern. The roof form is a gambrel variant with the curb placed quite close to the ridge.
- Specified form: 2 stories, gambrel roof, clapboard walls, eave 6.0 m, peak 9.6 m, features ['cupola', 'special'].
- Footprint local 31.4x31.3 m, area 731 m2, bbox fill 0.74.

## Stages / judge summary
1. Footprint lock + massing (gambrel roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation, cornice. Judge (same-agent) scores mean 3.66, footprint 3.97.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.78.

Verdict: PASS (mean 3.78, footprint fit 3.97); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
