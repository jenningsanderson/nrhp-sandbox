---
nrhp_ref: '82004259'
nrhp_refs_all:
- '82004259'
name: Goldendale Free Public Library
state: washington
county: Klickitat
county_slug: klickitat
city: Goldendale
address: 131 W. Burgen
gers_id: 5cea7d8e-7440-4714-8bbd-217c98682f19
status: finished
publishable: true
held_reason: null
lon: -120.8243438
lat: 45.8202261
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004259
quality:
  verdict: finished
  score: 3.82
  mean: 3.82
  footprint_fit: 3.99
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.5
    materials: 3.7
    footprint: 3.99
    mean: 3.82
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/klickitat/index.yaml
---

# 82004259 — Goldendale Free Public Library

131 W. Burgen, Goldendale, Klickitat County, Washington.

Status **finished**. GERS `5cea7d8e-7440-4714-8bbd-217c98682f19` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.8243438, 45.8202261. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) physical appearance attach photo The Goldendale library is a rectangular brick building about 50' x 80' in a pleasant residential neighborhood near downtown Goldendale. The building has a gable roof of composition shingles with parapets at the gable ends. This feature is repeated on a small extension for the main entry on the south facade, Fenestration consists entirely of one-over-one double hung windows, with larger ones in front on the south facade. History The site of the library was purchased from James and Amanda Stackhouse in 1912 in anticipation of a Carnegie construction grant. The building was constructed in 1914, two years after the land purchase.
- Specified form: 1.5 stories, gable_x roof, brick walls, eave 4.5 m, peak 8.7 m, features [].
- Footprint local 29.4x15.8 m, area 348 m2, bbox fill 0.75.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.7, footprint 3.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.82.

Verdict: PASS (mean 3.82, footprint fit 3.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
