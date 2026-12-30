---
nrhp_ref: '00001446'
nrhp_refs_all:
- '00001446'
name: Rosebush House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 3318 N. Marguerite Rd.
gers_id: 06a5e0b1-735d-41f7-a5f6-fe06a5c6b1d7
status: finished
publishable: true
held_reason: null
lon: -117.2851277
lat: 47.6875259
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001446
quality:
  verdict: finished
  score: 4.18
  mean: 4.18
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 5.0
    mean: 4.18
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 00001446 — Rosebush House

3318 N. Marguerite Rd., Spokane, Spokane County, Washington.

Status **finished**. GERS `06a5e0b1-735d-41f7-a5f6-fe06a5c6b1d7` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.2851277, 47.6875259. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: It is a two-story, side-gabled dwelling with a false-thatched roof, exterior stucco wall cladding, decorative false half-timbering, massive chimneys with multiple chimney pots, tall multipaned casement windows, and batten doors with wrought-iron straps and hinges. Echoing the design of the house, the unattached garage rises one and one-half stories and features a steeply pitched false-thatched • roof, exterior stucco wall cladding, leaded-glass casement windows, and a prominent arched castle-like front entrance and gate. The interior of the garage is finished and includes decorative false brick-arched horse stalls on the first floor, a large living space designed for domestic help on the second floor, and a billiard room in the basement. The interior of the Rosebush House also reflects French Eclectic style elements featured in mahogany and oak woodwork, a decorative wrought-iron balustr
- Specified form: 1.5 stories, gable_x roof, stucco walls, eave 4.5 m, peak 8.7 m, features ['porch', 'dormers', 'chimney', 'balcony', 'arch', 'columns'].
- Footprint local 12.8x12.1 m, area 155 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 4.06, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.18.

Verdict: PASS (mean 4.18, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
