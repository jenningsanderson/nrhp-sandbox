---
nrhp_ref: 07000834
nrhp_refs_all:
- 07000834
name: Thomas, Dr. Charles and Elsie, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1212 N. Summit Blvd.
gers_id: 6a7259a0-6b6e-4854-a0c8-be60de690e2f
status: finished
publishable: true
held_reason: null
lon: -117.4576336
lat: 47.6684604
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000834.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000834.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000834
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 4.48
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 4.48
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 07000834 — Thomas, Dr. Charles and Elsie, House

1212 N. Summit Blvd., Spokane, Spokane County, Washington.

Status **finished**. GERS `6a7259a0-6b6e-4854-a0c8-be60de690e2f` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4576336, 47.6684604. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET DR. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1907-1912 and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical References Bibliography (Cite t
- Specified form: 2 stories, hip roof, stucco walls, eave 6.0 m, peak 10.2 m, features ['porch', 'dormers', 'chimney', 'balcony', 'arch', 'columns'].
- Footprint local 28.3x20.4 m, area 501 m2, bbox fill 0.87.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.95, footprint 4.48.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 4.48); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
