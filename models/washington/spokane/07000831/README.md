---
nrhp_ref: 07000831
nrhp_refs_all:
- 07000831
name: Solby, William and Margaret, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1325 E. 20th Ave.
gers_id: a6ab0e69-cf2e-4202-9751-4fa712ffc5e3
status: finished
publishable: true
held_reason: null
lon: -117.3904326
lat: 47.6371056
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000831
quality:
  verdict: finished
  score: 3.88
  mean: 3.88
  footprint_fit: 4.04
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.04
    mean: 3.88
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 07000831 — Solby, William and Margaret, House

1325 E. 20th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `a6ab0e69-cf2e-4202-9751-4fa712ffc5e3` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3904326, 47.6371056. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET SOLBY, WILLIAM & MARGARET. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have ART made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1926-1928 and distinguishable entity whose components lack individual distinction. ___ D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical Ref
- Specified form: 1 stories, gable_x roof, stucco walls, eave 3.0 m, peak 7.2 m, features ['porch', 'balcony'].
- Footprint local 14.8x14.2 m, area 159 m2, bbox fill 0.76.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation. Judge (same-agent) scores mean 3.76, footprint 4.04.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.88.

Verdict: PASS (mean 3.88, footprint fit 4.04); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
