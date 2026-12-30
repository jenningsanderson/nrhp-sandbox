---
nrhp_ref: '10000417'
nrhp_refs_all:
- '10000417'
name: Dodd House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 603 S Arthur St
gers_id: 0da2e155-52fb-496a-867e-5e2619661f56
status: finished
publishable: true
held_reason: null
lon: -117.3948992
lat: 47.6509069
eave_height_m: 8.1
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000417
quality:
  verdict: finished
  score: 4.04
  mean: 4.04
  footprint_fit: 4.71
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.71
    mean: 4.04
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 10000417 — Dodd House

603 S Arthur St, Spokane, Spokane County, Washington.

Status **finished**. GERS `0da2e155-52fb-496a-867e-5e2619661f56` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3948992, 47.6509069. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET DODD, JOHN BRUCE & SONORA SMART, HOUSE SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) SOCIAL HISTORY Property is associated with events that have ARCHITECTURE made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1913-1950 and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information impor
- Specified form: 2.5 stories, gable_x roof, shingle walls, eave 8.1 m, peak 11.5 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 16.4x13.6 m, area 207 m2, bbox fill 0.93.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: shingle texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.92, footprint 4.71.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.04.

Verdict: PASS (mean 4.04, footprint fit 4.71); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
