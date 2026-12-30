---
nrhp_ref: '90000670'
nrhp_refs_all:
- '90000670'
name: Winslow, Colburn T., House
state: washington
county: Stevens
county_slug: stevens
city: Colville
address: 458 E. 2nd St.
gers_id: 30f98025-2d0b-4272-b2d7-4c2ad0d0d439
status: finished
publishable: true
held_reason: null
lon: -117.9003641
lat: 48.5452588
eave_height_m: 7.5
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000670
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 4.5
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.5
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/stevens/index.yaml
---

# 90000670 — Winslow, Colburn T., House

458 E. 2nd St., Colville, Stevens County, Washington.

Status **finished**. GERS `30f98025-2d0b-4272-b2d7-4c2ad0d0d439` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.9003641, 48.5452588. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Winslow house is a wood frame American Foursquare located in a residential neighborhood about two blocks east of the Colville business district. A frame carriage house, built a few years later, is located at the rear of the lot. The Winslow house is one of the largest residences in the city, and is distinguished from its neighbors (mostly smaller frame cottages) in both size and style. The house is constructed of a balloon frame resting on a rough face cut stone foundation. Square in both plan and mass, the house measures 40 feet on all sides, rises two and one-half stories, and is capped by a steeply pitched hip roof, with hip roof dormers projecting on all four slopes.
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 7.5 m, peak 10.7 m, features ['porch', 'dormers', 'chimney', 'columns', 'bay_window'].
- Footprint local 16.7x13.0 m, area 190 m2, bbox fill 0.88.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.93, footprint 4.5.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 4.5); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
