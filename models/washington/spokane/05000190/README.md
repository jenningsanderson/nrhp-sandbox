---
nrhp_ref: 05000190
nrhp_refs_all:
- 05000190
name: Opportunity Township Hall
state: washington
county: Spokane
county_slug: spokane
city: Spokane Valley
address: 12114 E. Sprague Ave.
gers_id: 6fa6cda7-e7cb-4701-a067-78ee215492e4
status: finished
publishable: true
held_reason: null
lon: -117.2418549
lat: 47.6568781
eave_height_m: 4.5
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000190
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 4.99
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.99
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 05000190 — Opportunity Township Hall

12114 E. Sprague Ave., Spokane Valley, Spokane County, Washington.

Status **finished**. GERS `6fa6cda7-e7cb-4701-a067-78ee215492e4` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.2418549, 47.6568781. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET OPPORTUNITY TOWNSHIP HALL SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Architecture X A Property is associated with events that have Politics / Government made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1912-1948 and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information importa
- Specified form: 1.5 stories, flat roof, brick walls, eave 4.5 m, peak 5.0 m, features ['chimney', 'columns'].
- Footprint local 20.3x12.2 m, area 247 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, chimney. Judge (same-agent) scores mean 3.95, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 4.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
