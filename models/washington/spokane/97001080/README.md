---
nrhp_ref: '97001080'
nrhp_refs_all:
- '97001080'
name: Globe Hotel, The
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 204 N. Division St.
gers_id: 3a0c50ab-4cc3-494b-9087-a093796f7912
status: finished
publishable: true
held_reason: null
lon: -117.4107297
lat: 47.6594366
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001080
quality:
  verdict: finished
  score: 3.84
  mean: 3.84
  footprint_fit: 3.82
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 3.82
    mean: 3.84
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 97001080 — Globe Hotel, The

204 N. Division St., Spokane, Spokane County, Washington.

Status **finished**. GERS `3a0c50ab-4cc3-494b-9087-a093796f7912` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4107297, 47.6594366. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) Name of Property County and State 8. Statement of Significance Applicable National Register Criteria 'Areas of Significance (Mark "x" in one or more boxes for the criteria qualifying the property (Enter categories from instructions) National Register listing.) COMMUNITY PLANNING AND DEVELOPMENT C3 A Property is associated with events that have made a significant contribution to the broad patterns of ARCHITECTURE our history. K C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack Period of Significance individual distinction. 1908 - 1947 D D Property has yielded, or is likely to yield, information import
- Specified form: 3 stories, flat roof, clapboard walls, eave 10.2 m, peak 10.7 m, features ['marquee', 'storefront'].
- Footprint local 41.8x29.7 m, area 877 m2, bbox fill 0.71.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, marquee, storefront.
3. Materials + refinement: clapboard texture, foundation, cornice. Judge (same-agent) scores mean 3.72, footprint 3.82.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.84.

Verdict: PASS (mean 3.84, footprint fit 3.82); ships with quality noted.

## Gaps
- Footprint fill 0.71 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
