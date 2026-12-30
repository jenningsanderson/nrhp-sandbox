---
nrhp_ref: '82004268'
nrhp_refs_all:
- '82004268'
name: Waring, Guy, Cabin
state: washington
county: Okanogan
county_slug: okanogan
city: Winthrop
address: 285 Castle Ave.
gers_id: a095efd5-d6eb-43c3-9243-251fd9d763ba
status: finished
publishable: true
held_reason: null
lon: -120.1818589
lat: 48.4766754
eave_height_m: 3.0
total_height_m: 6.52
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004268
quality:
  verdict: finished
  score: 4.02
  mean: 4.02
  footprint_fit: 4.76
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.76
    mean: 4.02
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/okanogan/index.yaml
---

# 82004268 — Waring, Guy, Cabin

285 Castle Ave., Winthrop, Okanogan County, Washington.

Status **finished**. GERS `a095efd5-d6eb-43c3-9243-251fd9d763ba` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.1818589, 48.4766754. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: A low pitch gable roof which runs the length of the house is now clad with metal, but an early photograph shows a roof of wood shakes. The cabin is built up of round peeled pine logs, six to eight inches in diameter, chinked with mortar. The roof of the cabin has been extended along its north or front facade to form a nearly continuous covered front porch with log posts and railings. Windows for the most part are paired casements with four panes per sash. Two brick chimneys appear along the ridge of the gable roof, associated with two fireplaces that once divided the interior of the cabin into three rooms. . ... , . , ., .
- Specified form: 1 stories, gable_x roof, log walls, eave 3.0 m, peak 6.52 m, features ['porch', 'chimney', 'special'].
- Footprint local 20.7x8.5 m, area 165 m2, bbox fill 0.94.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: log texture, foundation, chimney. Judge (same-agent) scores mean 3.9, footprint 4.76.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.02.

Verdict: PASS (mean 4.02, footprint fit 4.76); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
