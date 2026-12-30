---
nrhp_ref: '94000798'
nrhp_refs_all:
- '94000798'
name: Hotel Upton
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: S. 106 Cedar St.
gers_id: 6603354a-03b1-4003-ae26-c7eac2dc8306
status: finished
publishable: true
held_reason: null
lon: -117.4327591
lat: 47.647554
eave_height_m: 13.6
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000798
quality:
  verdict: finished
  score: 3.86
  mean: 3.86
  footprint_fit: 3.82
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 3.82
    mean: 3.86
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 94000798 — Hotel Upton

S. 106 Cedar St., Spokane, Spokane County, Washington.

Status **finished**. GERS `6603354a-03b1-4003-ae26-c7eac2dc8306` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4327591, 47.6475540. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) USOI/NPS NRHP Registration Form Property NaroeThe Hotel Upton County and State Spokane Co. WA Page 3 Applicable National Register Criteria (Mark "x" in one or more boxes for the criteria qualifying the property National Register listing.) _X_ A Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. _X_ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information important in prehistory or h
- Specified form: 4 stories, flat roof, brick walls, eave 13.6 m, peak 14.1 m, features ['dome', 'storefront', 'columns'].
- Footprint local 16.5x23.7 m, area 276 m2, bbox fill 0.70.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.74, footprint 3.82.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.86.

Verdict: PASS (mean 3.86, footprint fit 3.82); ships with quality noted.

## Gaps
- Footprint fill 0.70 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
