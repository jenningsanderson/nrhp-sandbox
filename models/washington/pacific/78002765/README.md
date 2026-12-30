---
nrhp_ref: '78002765'
nrhp_refs_all:
- '78002765'
name: Shelburne Hotel
state: washington
county: Pacific
county_slug: pacific
city: Seaview
address: WA 103 and K St.
gers_id: 93c50cd9-91a1-446b-b893-81b05fa6f609
status: finished
publishable: true
held_reason: null
lon: -124.0551239
lat: 46.3348727
eave_height_m: 7.5
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002765
quality:
  verdict: finished
  score: 3.95
  mean: 3.95
  footprint_fit: 4.12
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.12
    mean: 3.95
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 78002765 — Shelburne Hotel

WA 103 and K St., Seaview, Pacific County, Washington.

Status **finished**. GERS `93c50cd9-91a1-446b-b893-81b05fa6f609` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -124.0551239, 46.3348727. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The peninsula is bounded on the east by Willapa Bay, on the south by the mouth of the Columbia River, and on the west by the Pacific Ocean. All nature's gifts of flora and fauna - including Dungeness crabs, bay oysters, salmon, sturgeon, and assorted fishes have lured tourists to the Peninsula since Jonathan L. Stout's son-in-law, Charles Beaver, was the talented builder of this two and one-half story Victorian house that comprises half of the present-day inn. The early inn has a basic "L" shaped plan and an intersecting gabled roof with boxed eaves. Windows set diagonally across the corners of the building on the ground floor are trimmed with jigsawn ornament of simple design.
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 7.5 m, peak 11.7 m, features ['porch', 'tower', 'dormers', 'bay_window'].
- Footprint local 32.9x25.3 m, area 649 m2, bbox fill 0.78.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: clapboard texture, foundation, dormers. Judge (same-agent) scores mean 3.83, footprint 4.12.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.95.

Verdict: PASS (mean 3.95, footprint fit 4.12); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
