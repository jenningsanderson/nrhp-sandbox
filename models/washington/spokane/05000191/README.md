---
nrhp_ref: 05000191
nrhp_refs_all:
- 05000191
name: Peyton Building and Peyton Annex
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 722 W. Sprague Ave./10 N. Post St.
gers_id: 08d0cb14-4871-448f-be71-b878d276764f
status: held
publishable: false
held_reason: Large/merged footprint 16086 m2; matched building modelled, complex simplification
  flagged; Unseen elevations inferred plain; ornament simplified
lon: -117.4236598
lat: 47.6596677
eave_height_m: 20.4
total_height_m: 20.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000191
quality:
  verdict: held
  score: 3.74
  mean: 3.74
  footprint_fit: 2.84
  scores:
    massing: 4.1
    openings: 4.0
    features: 4.04
    materials: 3.7
    footprint: 2.84
    mean: 3.74
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 05000191 — Peyton Building and Peyton Annex

722 W. Sprague Ave./10 N. Post St., Spokane, Spokane County, Washington.

Status **held** — held: Large/merged footprint 16086 m2; matched building modelled, complex simplification flagged; Unseen elevations inferred plain; ornament simplified. GERS `08d0cb14-4871-448f-be71-b878d276764f` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4236598, 47.6596677. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET Peyton Building and Peyton Annex, Spokane Spokane, WA Page 3 of 4 8. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) Commerce A Property is associated with events that have made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Criteria Considerations Significant Dates (Mark "x" in all the boxes that apply.) 1890 Great Eastern Building built_______ Property is: 1898 Fire destroys interior of Great Eastern A owed by a religious institution or used for Building and Peyton Building built from religious purposes. remaining 
- Specified form: 6 stories, flat roof, brick walls, eave 20.4 m, peak 20.9 m, features ['storefront', 'arch', 'columns'].
- Footprint local 201.4x92.7 m, area 16086 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 6 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.55, footprint 2.84.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.67.
6. Secondary elevations + frieze; re-judge mean 3.74, ships held with quality noted.
Verdict: HELD (mean 3.74, footprint fit 2.84); ships with quality noted.

## Gaps
- Large/merged footprint 16086 m2; matched building modelled, complex simplification flagged
- Unseen elevations inferred plain; ornament simplified
