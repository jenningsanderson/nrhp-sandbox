---
nrhp_ref: '86000957'
nrhp_refs_all:
- '86000957'
name: Ramsay House
state: washington
county: Kittitas
county_slug: kittitas
city: Ellensburg
address: 215 E. Ninth
gers_id: db9f9674-355b-4e11-a07e-5502563e053d
status: finished
publishable: true
held_reason: null
lon: -120.5436406
lat: 47.0011147
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000957
quality:
  verdict: finished
  score: 4.0
  mean: 4.0
  footprint_fit: 4.23
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.23
    mean: 4.0
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 86000957 — Ramsay House

215 E. Ninth, Ellensburg, Kittitas County, Washington.

Status **finished**. GERS `db9f9674-355b-4e11-a07e-5502563e053d` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.5436406, 47.0011147. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (iff known) physical appearance The Ramsay House is a two story frame bungalow designed in the Craftsman Style by Canadian architect Samuel Maclure. The first floor is raised roughly five feet off the ground and the upper floor is enclosed within a broad hipped roof of multiple levels. Six large dormers pierce the roof at varying levels; the large southeast bedroom dormer was added during the early history of the house. The roof, originally covered with cedar shingles, is now covered with asbestos shingles. An enclosed veranda extends around the southeast corner of the house; the veranda roof is supported by battered columns resting on a solid shingled balustrade which, in turn, is supported upon a lattice and masonry pier foundation.
- Specified form: 2 stories, hip roof, clapboard walls, eave 6.0 m, peak 9.2 m, features ['porch', 'dormers', 'balcony', 'columns', 'bay_window'].
- Footprint local 19.0x15.3 m, area 234 m2, bbox fill 0.81.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.88, footprint 4.23.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.0.

Verdict: PASS (mean 4.0, footprint fit 4.23); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
