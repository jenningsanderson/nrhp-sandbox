---
nrhp_ref: '94001439'
nrhp_refs_all:
- '94001439'
name: Spokane Fire Station No. 3
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1229 N. Monroe St.
gers_id: 5066b60e-2c3e-4885-b630-fdbd2ee2c40b
status: finished
publishable: true
held_reason: null
lon: -117.4271246
lat: 47.6690287
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001439
quality:
  verdict: finished
  score: 4.1
  mean: 4.1
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 5.0
    mean: 4.1
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 94001439 — Spokane Fire Station No. 3

1229 N. Monroe St., Spokane, Spokane County, Washington.

Status **finished**. GERS `5066b60e-2c3e-4885-b630-fdbd2ee2c40b` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4271246, 47.6690287. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) (See continuation) Spokane Fire Station No. 3 Spokane County, WA Name of Property County and State 8. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" In one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing.) COMMUNITY PLANNING AND DEVELOPMENT 13 A Property is associated with events that have made a significant contribution to the broad patterns of our history. D C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack Period of Significance individual distinction. 1912-1928 D D Property 
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['tower', 'cupola', 'dormers'].
- Footprint local 29.5x15.0 m, area 443 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.98, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.1.

Verdict: PASS (mean 4.1, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
