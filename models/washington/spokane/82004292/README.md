---
nrhp_ref: '82004292'
nrhp_refs_all:
- '82004292'
name: Spokane Public Library
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 925 W. Montgomery St.
gers_id: 07b39c1c-2daa-47e7-86e2-fd59ab694c1e
status: finished
publishable: true
held_reason: null
lon: -117.4263174
lat: 47.6783847
eave_height_m: 3.0
total_height_m: 6.77
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004292
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 5.0
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 82004292 — Spokane Public Library

925 W. Montgomery St., Spokane, Spokane County, Washington.

Status **finished**. GERS `07b39c1c-2daa-47e7-86e2-fd59ab694c1e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4263174, 47.6783847. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The building is one story over a daylight basement, and is constructed of red brick. It has a hip roof of beautiful red, green and purple slate shingles. The main entrance is located in the center of the longer side and features a brick stairway and a small porch supported by Doric order columns. The outstanding features of this building are the roof and the main floor windows. Sets of three large windows flank the entrance, with an identical one on the end.
- Specified form: 1 stories, hip roof, brick walls, eave 3.0 m, peak 6.77 m, features ['porch', 'columns'].
- Footprint local 22.8x9.3 m, area 212 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.95, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
