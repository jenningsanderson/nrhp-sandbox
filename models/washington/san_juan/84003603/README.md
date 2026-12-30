---
nrhp_ref: '84003603'
nrhp_refs_all:
- '84003603'
name: San Juan County Courthouse
state: washington
county: San Juan
county_slug: san_juan
city: Friday Harbor
address: 350 N. Court St.
gers_id: 7f6112e1-f250-4eed-981e-c86124a2138b
status: finished
publishable: true
held_reason: null
lon: -123.0188144
lat: 48.5359328
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003603.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003603.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003603
quality:
  verdict: finished
  score: 3.7
  mean: 3.7
  footprint_fit: 3.28
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 3.28
    mean: 3.7
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/san_juan/index.yaml
---

# 84003603 — San Juan County Courthouse

350 N. Court St., Friday Harbor, San Juan County, Washington.

Status **finished**. GERS `7f6112e1-f250-4eed-981e-c86124a2138b` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -123.0188144, 48.5359328. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) physical appearance The San Juan County Courthouse is a large, two story brick structure located in the town of Friday Harbor on San Juan Island. The structure has been altered several times throughout its history. The most prominent change is due to the addition of a new courthouse on the north facade in 1982. The surrounding area consists mainly of vacant land and one to two story homes and small businesses. This foundation has bar-covered windows on its northeast and southeast facades that once lit its basement jail.
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['chimney'].
- Footprint local 49.5x51.6 m, area 1459 m2, bbox fill 0.57.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.58, footprint 3.28.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.7.

Verdict: PASS (mean 3.7, footprint fit 3.28); ships with quality noted.

## Gaps
- Footprint fill 0.57 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
