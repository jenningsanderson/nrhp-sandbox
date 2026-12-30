---
nrhp_ref: '89000210'
nrhp_refs_all:
- '89000210'
name: Milwaukee Road Bunkhouse
state: washington
county: Kittitas
county_slug: kittitas
city: South Cle Elum
address: 526 Marie
gers_id: 18dcf854-db68-4c9f-ba7b-4641e51a2025
status: finished
publishable: true
held_reason: null
lon: -120.9534546
lat: 47.1828999
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000210
quality:
  verdict: finished
  score: 3.85
  mean: 3.85
  footprint_fit: 3.9
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 3.9
    mean: 3.85
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 89000210 — Milwaukee Road Bunkhouse

526 Marie, South Cle Elum, Kittitas County, Washington.

Status **finished**. GERS `18dcf854-db68-4c9f-ba7b-4641e51a2025` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.9534546, 47.1828999. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Milwaukee Road Bunkhouse is a two story wood frame structure located in the railroad community of South Cle Elum in the eastern foothills of the Cascade Mountains. Built in 1909, the 32-room bunkhouse is sited across the tracks from the original depot, substation, and operators 1 bungalows. The bunkhouse was moved to its current site from a location closer to the depot in 1920 to accommodate the newly constructed substation. But the structure retains good integrity including the original siding, fenestration, and floor plan. The bunkhouse is a two story structure, built on a L-shaped plan, with a front-gabled unit (measuring 21 feet across the gable ends and 51 feet along the sides) and a recessed, perpendicular side-gabled wing (which measures 51 feet across the facade and 28 feet along the side).
- Specified form: 2 stories, gable_x roof, clapboard walls, eave 6.0 m, peak 10.2 m, features ['porch', 'chimney'].
- Footprint local 24.8x18.3 m, area 329 m2, bbox fill 0.72.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, chimney. Judge (same-agent) scores mean 3.73, footprint 3.9.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.85.

Verdict: PASS (mean 3.85, footprint fit 3.9); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
