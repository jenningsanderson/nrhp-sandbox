---
nrhp_ref: 05000921
nrhp_refs_all:
- 05000921
name: Bell, Dr. Robert and Jessie, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 917 S. Lincoln St.
gers_id: 73fc938b-3517-46a6-94c2-389c2350b038
status: finished
publishable: true
held_reason: null
lon: -117.4242325
lat: 47.6469528
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000921.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000921.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000921
quality:
  verdict: finished
  score: 3.99
  mean: 3.99
  footprint_fit: 4.32
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.32
    mean: 3.99
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 05000921 — Bell, Dr. Robert and Jessie, House

917 S. Lincoln St., Spokane, Spokane County, Washington.

Status **finished**. GERS `73fc938b-3517-46a6-94c2-389c2350b038` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4242325, 47.6469528. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET DR. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) SEE CONTINUATION SHEET Previous documentation on file (NPS): Primary location of additional data: __ preliminary determination of individual listing X State Historic Preservation Office (36 CFR 67) has been requested __ Other State agency 
- Specified form: 2 stories, hip roof, stucco walls, eave 6.6 m, peak 9.8 m, features ['porch', 'chimney', 'balcony', 'columns'].
- Footprint local 16.8x15.7 m, area 218 m2, bbox fill 0.83.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.87, footprint 4.32.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.99.

Verdict: PASS (mean 3.99, footprint fit 4.32); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
