---
nrhp_ref: '13001061'
nrhp_refs_all:
- '13001061'
name: Finch, John A., School
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: N. 3717 Milton St.
gers_id: 406ae966-ae7f-4749-b0d1-883fdc731a26
status: finished
publishable: true
held_reason: null
lon: -117.4533398
lat: 47.6922489
eave_height_m: 4.24
total_height_m: 4.74
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001061
quality:
  verdict: finished
  score: 3.5
  mean: 3.5
  footprint_fit: 3.73
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.67
    materials: 3.2
    footprint: 3.73
    mean: 3.5
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 13001061 — Finch, John A., School

N. 3717 Milton St., Spokane, Spokane County, Washington.

Status **finished**. GERS `406ae966-ae7f-4749-b0d1-883fdc731a26` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4533398, 47.6922489. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET I John A. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) EDUCATION X A Property is associated with events that have ARCHITECTURE made a significant contribution to the broad patterns of our history. D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite the books, articles, and other sources used in preparing this form.) SEE CONTINUATION SHEET Previous documentation on file (NPS): Primary location of additional data: preliminary determination of individual listing X State Historic Preservation Office (36 CFR 67) has been requested Other
- Specified form: 1 stories, flat roof, brick walls, eave 4.24 m, peak 4.74 m, features ['porch', 'chimney', 'columns', 'bay_window'].
- Footprint local 88.1x92.1 m, area 7366 m2, bbox fill 0.91.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.38, footprint 3.73.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.5.

Verdict: PASS (mean 3.5, footprint fit 3.73); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Large/merged footprint 7366 m2; matched building modelled, complex simplification flagged
- Unseen elevations inferred plain; ornament simplified
