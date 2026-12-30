---
nrhp_ref: '75001874'
nrhp_refs_all:
- '75001874'
name: Davenport Hotel
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 807 W. Sprague
gers_id: cc037974-7b5b-4af6-8f75-0ab3f13150dc
status: finished
publishable: true
held_reason: null
lon: -117.4244596
lat: 47.6568812
eave_height_m: 40.8
total_height_m: 41.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001874
quality:
  verdict: finished
  score: 4.12
  mean: 4.12
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 5.0
    mean: 4.12
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 75001874 — Davenport Hotel

807 W. Sprague, Spokane, Spokane County, Washington.

Status **finished**. GERS `cc037974-7b5b-4af6-8f75-0ab3f13150dc` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4244596, 47.6568812. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See Continuation Sheets Davenport Hotel Spokane County, WA 8. Statement of Significance Applicable National Register Criteria (Mark "x" Areas of Significance in one or more boxes for the criteria qualifying the property (Enter categories from instructions) for National Register listing) Architecture X A Property is associated with events Entertainment/Recreation that have made a significant contribution Community Planning & Development to the broad patterns of our history. Period of Significance 1914 to 1945 period of operation by Louis X C Property embodies the distinctive Davenport characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant Significant Dates and distinguishable entity whose 
- Specified form: 12 stories, flat roof, clapboard walls, eave 40.8 m, peak 41.3 m, features ['balcony', 'marquee', 'storefront', 'columns', 'special'].
- Footprint local 62.5x47.1 m, area 2945 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 12 stories).
2. Identity: regular front/side openings, door/steps, marquee, storefront.
3. Materials + refinement: clapboard texture, foundation, cornice. Judge (same-agent) scores mean 4.0, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.12.

Verdict: PASS (mean 4.12, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
