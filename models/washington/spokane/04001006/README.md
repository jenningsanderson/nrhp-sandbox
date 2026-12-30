---
nrhp_ref: '04001006'
nrhp_refs_all:
- '04001006'
name: Brooks, Kenneth and Edna, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 723 W. Sumner Ave.
gers_id: d679db7e-c260-473a-ade1-e79494bf89ec
status: finished
publishable: true
held_reason: null
lon: -117.4220263
lat: 47.6465065
eave_height_m: 3.0
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001006
quality:
  verdict: finished
  score: 4.1
  mean: 4.1
  footprint_fit: 4.99
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.99
    mean: 4.1
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 04001006 — Brooks, Kenneth and Edna, House

723 W. Sumner Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `d679db7e-c260-473a-ade1-e79494bf89ec` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4220263, 47.6465065. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet KENNETH & EDNA BROOKS HOUSE SPOKANE COUNTY, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) ARCHITECTURE __ A Property is associated with events that have made a significant contribution to the broad patterns of our history. X_ C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1956-1963 method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual Significant Dates distinction. __1956______ 1963 D Property has yielded, or is
- Specified form: 1 stories, hip roof, log walls, eave 3.0 m, peak 6.2 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 16.1x14.2 m, area 229 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: log texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.98, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.1.

Verdict: PASS (mean 4.1, footprint fit 4.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
