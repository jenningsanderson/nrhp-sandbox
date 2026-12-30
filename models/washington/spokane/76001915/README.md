---
nrhp_ref: '76001915'
nrhp_refs_all:
- '76001915'
name: Hallett House
state: washington
county: Spokane
county_slug: spokane
city: Medical Lake
address: E. 623 Lake, SE
gers_id: 296dc686-173c-4059-a0a3-1e8562d666f9
status: finished
publishable: true
held_reason: null
lon: -117.6749032
lat: 47.5731221
eave_height_m: 7.5
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001915
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 4.68
  scores:
    massing: 3.8
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 4.68
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 76001915 — Hallett House

E. 623 Lake, SE, Medical Lake, Spokane County, Washington.

Status **finished**. GERS `296dc686-173c-4059-a0a3-1e8562d666f9` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.6749032, 47.5731221. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE The Hallett House is a substantial two-and-a-half story brick residence on a granite foundation. Basically the house is rectangular in plan with a longitudinal gable roof, although this can only be perceived from the back. The south and east sides facing the street are complicated by a suprising variety of irregular projections; the somewhat simpler west facade includes a short center, gable wing with a two-story bay window and a one-story arcaded veranda; while at the rear the wall surface is unrelieved except for decorative brickwork. The veranda is continuous from the west side across the front, or south facade until it joins a three-story rectangular corner tower facing the intersection. This tower projects at an oblique angle from the side of a similar, contiguous tower that stands off center on the front wall.
- Specified form: 2.5 stories, mansard roof, clapboard walls, eave 7.5 m, peak 11.7 m, features ['porch', 'dormers', 'chimney', 'arch', 'columns', 'bay_window'].
- Footprint local 16.5x11.2 m, area 170 m2, bbox fill 0.92.

## Stages / judge summary
1. Footprint lock + massing (mansard roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.93, footprint 4.68.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 4.68); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
