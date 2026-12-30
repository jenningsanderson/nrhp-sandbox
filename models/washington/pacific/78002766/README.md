---
nrhp_ref: '78002766'
nrhp_refs_all:
- '78002766'
name: Tokeland Hotel
state: washington
county: Pacific
county_slug: pacific
city: Tokeland
address: Kindred Ave. and Hotel Rd.
gers_id: f075efa0-ef76-42d1-adfd-1092cbe2912e
status: finished
publishable: true
held_reason: null
lon: -123.9845239
lat: 46.7083974
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002766.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002766.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002766
quality:
  verdict: finished
  score: 3.98
  mean: 3.98
  footprint_fit: 4.69
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 4.69
    mean: 3.98
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 78002766 — Tokeland Hotel

Kindred Ave. and Hotel Rd., Tokeland, Pacific County, Washington.

Status **finished**. GERS `f075efa0-ef76-42d1-adfd-1092cbe2912e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -123.9845239, 46.7083974. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE The Tokeland Hotel stands on Toke Point, a windswept peninsula off the north shore of Washington's Willapa Bay. The present-day "front" elevation of the hotel faces west, while the "rear" elevation commands a northeasterly view of the bay, across a landscaped lawn. To the north of the hotel property is a large frame tavern which is regularly open for business. The present-day: Tokeland Hotel is the result of at least three additions to the Kindred family farmhouse, first built in 1885. The original structure was a two-story wood frame building with a gabled roof and a brick fireplace built into the north wall.
- Specified form: 2 stories, gable_x roof, clapboard walls, eave 6.0 m, peak 10.2 m, features ['porch'].
- Footprint local 32.3x18.3 m, area 546 m2, bbox fill 0.92.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.86, footprint 4.69.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.98.

Verdict: PASS (mean 3.98, footprint fit 4.69); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
