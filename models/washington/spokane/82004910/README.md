---
nrhp_ref: '82004910'
nrhp_refs_all:
- '82004910'
name: Spokane Public Library
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 10 S. Cedar
gers_id: b7afd312-04c4-4bbc-a72a-4ccb0dbf4933
status: finished
publishable: true
held_reason: null
lon: -117.4330937
lat: 47.6567515
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004910
quality:
  verdict: finished
  score: 3.89
  mean: 3.89
  footprint_fit: 4.11
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.11
    mean: 3.89
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 82004910 — Spokane Public Library

10 S. Cedar, Spokane, Spokane County, Washington.

Status **finished**. GERS `b7afd312-04c4-4bbc-a72a-4ccb0dbf4933` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4330937, 47.6567515. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The main entrance is centered on the east facade, one of the long sides of the rectangle. The most prominent•feature of the building is its monumental portico supported by four Corinthian columns, which rise from near ground level to the portico at the roofline. The building is two stories above a daylight basement, except for the addition, which has an extra story. Fenestration consists of very large one-over- one double-hung windows. Some of these are slightly arched and have simulated brick voussoirs of'unusually great size.
- Specified form: 3 stories, hip roof, brick walls, eave 10.2 m, peak 14.4 m, features ['balcony', 'columns'].
- Footprint local 32.2x34.3 m, area 859 m2, bbox fill 0.78.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 3 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.77, footprint 4.11.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.89.

Verdict: PASS (mean 3.89, footprint fit 4.11); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
