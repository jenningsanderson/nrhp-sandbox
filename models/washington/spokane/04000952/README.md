---
nrhp_ref: 04000952
nrhp_refs_all:
- 04000952
name: Five Mile Prairie School
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 8621 N. Five Mile Rd.
gers_id: d65c38d2-49e6-4253-babe-5f987b1222a0
status: finished
publishable: true
held_reason: null
lon: -117.4542088
lat: 47.7366552
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000952.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000952.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000952
quality:
  verdict: finished
  score: 3.74
  mean: 3.74
  footprint_fit: 3.47
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 3.47
    mean: 3.74
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 04000952 — Five Mile Prairie School

8621 N. Five Mile Rd., Spokane, Spokane County, Washington.

Status **finished**. GERS `d65c38d2-49e6-4253-babe-5f987b1222a0` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4542088, 47.7366552. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET FIVE MILE PRAIRIE SCHOOL SPOKANE COUNTY, WA TPage 3 of 4" 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) EDUCATION & ARCHITECTURE X A Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) SEE CONTINUATION SHEET Previous documentation on file (NPS): Primary location of additional data: __ preliminary determination of individual listing X State Historic 
- Specified form: 1.5 stories, hip roof, brick walls, eave 4.5 m, peak 8.7 m, features ['porch'].
- Footprint local 31.8x23.8 m, area 467 m2, bbox fill 0.62.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.62, footprint 3.47.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.74.

Verdict: PASS (mean 3.74, footprint fit 3.47); ships with quality noted.

## Gaps
- Footprint fill 0.62 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
