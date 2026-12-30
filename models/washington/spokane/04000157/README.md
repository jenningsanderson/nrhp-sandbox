---
nrhp_ref: '04000157'
nrhp_refs_all:
- '04000157'
name: Corbin, Daniel C. and Anna, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 507 W. Seventh Ave.
gers_id: b1099505-4281-44ba-ac42-0b4237b5908a
status: finished
publishable: true
held_reason: null
lon: -117.4195941
lat: 47.6483856
eave_height_m: 8.1
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000157
quality:
  verdict: finished
  score: 3.99
  mean: 3.99
  footprint_fit: 4.33
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.33
    mean: 3.99
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 04000157 — Corbin, Daniel C. and Anna, House

507 W. Seventh Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `b1099505-4281-44ba-ac42-0b4237b5908a` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4195941, 47.6483856. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET DANIEL & ANNA CORBIN HOUSE SPOKANE COUNTY. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Architecture A Property is associated with events that have Commerce, Transportation made a significant contribution to the broad patterns Politics/Government of our history. X C Property embodies the distinctive characteristics Period of Significance of a type, period, or method of construction or represents the work of a master, or possesses high 1898-1918 artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, Significant Dat
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 8.1 m, peak 11.3 m, features ['porch', 'dormers', 'chimney', 'columns'].
- Footprint local 23.7x24.8 m, area 490 m2, bbox fill 0.83.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.87, footprint 4.33.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.99.

Verdict: PASS (mean 3.99, footprint fit 4.33); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
