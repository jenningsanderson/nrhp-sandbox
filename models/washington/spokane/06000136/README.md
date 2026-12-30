---
nrhp_ref: '06000136'
nrhp_refs_all:
- '06000136'
name: Wilbur, Ralston and Sarah, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 2525 E. 19th Ave.
gers_id: a8f4f86a-ad2e-49b6-8186-3bebdb511de9
status: finished
publishable: true
held_reason: null
lon: -117.372507
lat: 47.6386723
eave_height_m: 5.1
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000136
quality:
  verdict: finished
  score: 3.89
  mean: 3.89
  footprint_fit: 3.94
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 3.94
    mean: 3.89
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 06000136 — Wilbur, Ralston and Sarah, House

2525 E. 19th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `a8f4f86a-ad2e-49b6-8186-3bebdb511de9` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3725070, 47.6386723. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET WILBUR, RALSTON & SARAH HOUSE SPOKANE COUNTY, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE A Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) SEE CONTINUATION SHEET Previous documentation on file (NPS): Primary location of additional data: __ preliminary determination of individual listing X State Historic Preservatio
- Specified form: 1.5 stories, gable_x roof, clapboard walls, eave 5.1 m, peak 8.5 m, features ['porch', 'arch', 'columns'].
- Footprint local 28.2x19.0 m, area 394 m2, bbox fill 0.74.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.77, footprint 3.94.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.89.

Verdict: PASS (mean 3.89, footprint fit 3.94); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
