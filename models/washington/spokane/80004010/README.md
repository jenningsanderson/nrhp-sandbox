---
nrhp_ref: '80004010'
nrhp_refs_all:
- '80004010'
name: California Ranch
state: washington
county: Spokane
county_slug: spokane
city: Mica
address: E of Mica on Jackson and Belmont Rds.
gers_id: 9b36fa7e-cac4-43ef-bb66-b8ddb196bc1f
status: finished
publishable: true
held_reason: null
lon: -117.1948952
lat: 47.5579194
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004010
quality:
  verdict: finished
  score: 3.98
  mean: 3.98
  footprint_fit: 4.42
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.42
    mean: 3.98
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 80004010 — California Ranch

E of Mica on Jackson and Belmont Rds., Mica, Spokane County, Washington.

Status **finished**. GERS `9b36fa7e-cac4-43ef-bb66-b8ddb196bc1f` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.1948952, 47.5579194. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The exact dates that the buildings were constructed are unknown though the construction techniques, design and materials show the barn to be of the early period of settlement. The barn is built against a sloping hillside which allows entry to its three different levels from the outside. The upper level, used for hay storage, is even with the north slope of the hill making it possible to drive a wagon into the barn through the large, centrally located,double doors. A one-story lean-to extends the entire length of the south side of the barn and is set about 3 feet lower than the top section but 3 feet higher than the basement, giving the barn a split-level effect. The roof, a simple gable, is typical of early barns in the Northwest.
- Specified form: 1.5 stories, gable_x roof, clapboard walls, eave 4.5 m, peak 8.7 m, features ['cupola', 'dormers', 'storefront', 'special'].
- Footprint local 33.9x20.8 m, area 603 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: clapboard texture, foundation, dormers. Judge (same-agent) scores mean 3.86, footprint 4.42.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.98.

Verdict: PASS (mean 3.98, footprint fit 4.42); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
