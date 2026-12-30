---
nrhp_ref: '06000702'
nrhp_refs_all:
- '06000702'
name: Tuell, Frank and Maude, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 416 W. 22nd Ave.
gers_id: f4f563dc-fb9b-48ca-ba6c-6123dede2046
status: finished
publishable: true
held_reason: null
lon: -117.4184603
lat: 47.6365652
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000702.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000702.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000702
quality:
  verdict: finished
  score: 4.04
  mean: 4.04
  footprint_fit: 4.59
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.59
    mean: 4.04
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 06000702 — Tuell, Frank and Maude, House

416 W. 22nd Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `f4f563dc-fb9b-48ca-ba6c-6123dede2046` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4184603, 47.6365652. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET FRANK & MAUDE TUELL HOUSE SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE A Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. William Ballard, Ballard Plannary Company, G less than 50 years old or achieving significance architectural firm within the past 50 years. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) SEE CONTINUATION SHEET Previous documentat
- Specified form: 1 stories, hip roof, stucco walls, eave 3.0 m, peak 7.2 m, features ['porch', 'chimney', 'columns', 'bay_window'].
- Footprint local 19.7x11.9 m, area 210 m2, bbox fill 0.90.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, chimney. Judge (same-agent) scores mean 3.92, footprint 4.59.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.04.

Verdict: PASS (mean 4.04, footprint fit 4.59); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
