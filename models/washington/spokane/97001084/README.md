---
nrhp_ref: '97001084'
nrhp_refs_all:
- '97001084'
name: Roosevelt Hall
state: washington
county: Spokane
county_slug: spokane
city: Medical Lake
address: Eastern Washington Hospital
gers_id: 4b889064-959d-443f-acd3-7ba1845892ca
status: finished
publishable: true
held_reason: null
lon: -117.6969902
lat: 47.5717049
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001084
quality:
  verdict: finished
  score: 3.85
  mean: 3.85
  footprint_fit: 3.77
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 3.77
    mean: 3.85
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 97001084 — Roosevelt Hall

Eastern Washington Hospital, Medical Lake, Spokane County, Washington.

Status **finished**. GERS `4b889064-959d-443f-acd3-7ba1845892ca` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.6969902, 47.5717049. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets). USDI/NPS NRHP Registration Form Page Roosevelt Hall Spokane County, Washington Applicable National Register Criteria (Mark "x" in one or more boxes for the criteria qualifying the property for National Register Listing). [El A Property is associated with events that have made a significant contribution to the broad patterns of our history. D D Property has yielded, or is likely to yield, information important in prehistory or history. Previous documentation on file (NFS): Primary location of additional data: ___ preliminary determination of individual State Historic Preservation Office (36 CFR 67) has been requested _ Other State agency _ previously listed in the National Register _ Federal agency _ previously determined eligible by the National Register _ Local government _ designated a Nat
- Specified form: 1.5 stories, gable_x roof, brick walls, eave 4.5 m, peak 8.7 m, features ['dormers', 'chimney', 'bay_window'].
- Footprint local 43.7x18.0 m, area 543 m2, bbox fill 0.69.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.73, footprint 3.77.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.85.

Verdict: PASS (mean 3.85, footprint fit 3.77); ships with quality noted.

## Gaps
- Footprint fill 0.69 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
