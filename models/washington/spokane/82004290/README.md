---
nrhp_ref: '82004290'
nrhp_refs_all:
- '82004290'
name: Spokane Public Library
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 25 Altamont St.
gers_id: 02706373-d850-408f-af33-9ec8c0826d3b
status: finished
publishable: true
held_reason: null
lon: -117.3748808
lat: 47.6565544
eave_height_m: 6.0
total_height_m: 10.14
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004290
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 5.0
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 82004290 — Spokane Public Library

25 Altamont St., Spokane, Spokane County, Washington.

Status **finished**. GERS `02706373-d850-408f-af33-9ec8c0826d3b` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3748808, 47.6565544. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: It is a rectangular building with the long side and principal facade facing west. The front entrance is in the center of the west facade and features a modest pediment supported by two Doric columns and an arched transom above glass-paned doors. The entry is flanked by pairs of floor- to-ceiling casement windows decorated with cast-iron balcony railings. History This history of the Spokane Public Library's system of branches began in 1905 when one was opened in the basement of a school on the west side of Hangman (Latah) Creek. Among his works were the North Central high school, the Place department store, the Marshall-Wells Hardware Company building, and works in the Riverside Historic District.
- Specified form: 2 stories, hip roof, brick walls, eave 6.0 m, peak 10.14 m, features ['balcony', 'columns'].
- Footprint local 23.0x10.5 m, area 240 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.95, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
