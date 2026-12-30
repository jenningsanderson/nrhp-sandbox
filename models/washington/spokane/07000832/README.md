---
nrhp_ref: 07000832
nrhp_refs_all:
- 07000832
name: Ehrenberg, Gus and Florence, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1304 S. Cook St.
gers_id: 18c376a1-8dd0-4425-9fe4-6339d80edd79
status: finished
publishable: true
held_reason: null
lon: -117.3736832
lat: 47.6435555
eave_height_m: 5.1
total_height_m: 8.26
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000832
quality:
  verdict: finished
  score: 4.09
  mean: 4.09
  footprint_fit: 4.94
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.94
    mean: 4.09
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 07000832 — Ehrenberg, Gus and Florence, House

1304 S. Cook St., Spokane, Spokane County, Washington.

Status **finished**. GERS `18c376a1-8dd0-4425-9fe4-6339d80edd79` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3736832, 47.6435555. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property.) SEE CONTINUATION SHEET EHRENBERG, GUS & FLORENCE. Statement of Significance Applicable National Register Criteria Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the (Enter categories from instructions) property for National Register listing.) ARCHITECTURE Property is associated with events that have made a significant contribution to the broad patterns of our history. X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high Period of Significance artistic values, or represents a significant 1911 -1912 and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information important in prehistory or history. Major Bibliographical Referen
- Specified form: 1.5 stories, hip roof, stucco walls, eave 5.1 m, peak 8.26 m, features ['porch', 'dormers', 'chimney'].
- Footprint local 18.1x10.2 m, area 182 m2, bbox fill 0.98.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: stucco texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.97, footprint 4.94.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.09.

Verdict: PASS (mean 4.09, footprint fit 4.94); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
