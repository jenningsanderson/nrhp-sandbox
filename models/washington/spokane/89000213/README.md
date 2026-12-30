---
nrhp_ref: '89000213'
nrhp_refs_all:
- '89000213'
name: Cambern Dutch Shop Windmill
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: S. ll02 Perry
gers_id: f5ea533d-5305-49ac-ae0e-4dd7aed13c27
status: finished
publishable: true
held_reason: null
lon: -117.3901463
lat: 47.6453071
eave_height_m: 10.2
total_height_m: 13.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000213
quality:
  verdict: finished
  score: 3.98
  mean: 3.98
  footprint_fit: 4.55
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.55
    mean: 3.98
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 89000213 — Cambern Dutch Shop Windmill

S. ll02 Perry, Spokane, Spokane County, Washington.

Status **finished**. GERS `f5ea533d-5305-49ac-ae0e-4dd7aed13c27` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3901463, 47.6453071. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The windmill is a frame structure composed of a one story, hipped roof, rectangular shop, with a one story, hipped roof rear wing, and an octagonal tower to which is attached the four arms, or blades, of the windmill. The walls of the structure are faced in stucco, the roof is covered with composition shingles, and the eaves of the roof widely overhang the walls. The lower level of the windmill is dominated by the polygonal corner entry bay, which projects from the main structure at the intersection of Perry and 11th Streets. The first floor of the entry pavilion is lighted on three sides by single light windows in wood frames, with a single leaf door (not original) in the center facet of the bay. Rising from the roof above the bay is the octagonal tower, which serves as the shaft for the windmill.
- Specified form: 3 stories, hip roof, brick walls, eave 10.2 m, peak 13.55 m, features ['chimney', 'bay_window', 'special'].
- Footprint local 18.1x8.0 m, area 128 m2, bbox fill 0.89.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 3 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.86, footprint 4.55.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.98.

Verdict: PASS (mean 3.98, footprint fit 4.55); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
