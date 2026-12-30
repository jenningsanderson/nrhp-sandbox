---
nrhp_ref: 02001489
nrhp_refs_all:
- 02001489
name: Latah School
state: washington
county: Spokane
county_slug: spokane
city: Latah
address: 515 North Main
gers_id: 02f60120-6f2f-4b8d-a670-e2c0de537fcf
status: finished
publishable: true
held_reason: null
lon: -117.1567014
lat: 47.2835787
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001489
quality:
  verdict: finished
  score: 4.0
  mean: 4.0
  footprint_fit: 4.1
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 4.1
    mean: 4.0
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 02001489 — Latah School

515 North Main, Latah, Spokane County, Washington.

Status **finished**. GERS `02f60120-6f2f-4b8d-a670-e2c0de537fcf` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.1567014, 47.2835787. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheet LATAH SCHOOL SPOKANE COUNTY, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) EDUCATION _X _ A Property is associated with events that ARCHITECTURE have made a significant contribution to the broad patterns of our history. C Property embodies the distinctive Period of Significance characteristics of a type, period, or 1908-1961 method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual Significant Dates distinction. 1908 D Property has yielded, or is likely to yield in
- Specified form: 2 stories, hip roof, brick walls, eave 6.0 m, peak 9.2 m, features ['tower', 'dormers', 'chimney', 'balcony', 'arch', 'columns'].
- Footprint local 51.3x23.5 m, area 936 m2, bbox fill 0.78.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.88, footprint 4.1.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.0.

Verdict: PASS (mean 4.0, footprint fit 4.1); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
