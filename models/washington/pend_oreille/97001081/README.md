---
nrhp_ref: '97001081'
nrhp_refs_all:
- '97001081'
name: Pend Oreille Mines and Metals Building
state: washington
county: Pend Oreille
county_slug: pend_oreille
city: Metaline Falls
address: 103 S. Grandview St.
gers_id: fa64fe0f-e0d2-4f65-9430-97d2881e4224
status: finished
publishable: true
held_reason: null
lon: -117.3727531
lat: 48.8623179
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001081
quality:
  verdict: finished
  score: 4.0
  mean: 4.0
  footprint_fit: 4.62
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.62
    mean: 4.0
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pend_oreille/index.yaml
---

# 97001081 — Pend Oreille Mines and Metals Building

103 S. Grandview St., Metaline Falls, Pend Oreille County, Washington.

Status **finished**. GERS `fa64fe0f-e0d2-4f65-9430-97d2881e4224` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3727531, 48.8623179. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) USDI/NPS NRHP Registration Form Property Name Pend Oreille Mines & Metals Co. WA Page 3 Applicable National Register Criteria (Marie "x" in one or more boxes for the criteria qualifying the property for National Register listing.) X A Property is associated with events that have made a significant contribution to the broad patterns of our history. ___ B Property is associated with the lives of persons significant in our past. , X C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. ___ D Property has yielded, or is likely to yield, information important in prehistory or history. 
- Specified form: 3 stories, flat roof, brick walls, eave 10.2 m, peak 10.7 m, features ['chimney', 'storefront'].
- Footprint local 23.6x14.9 m, area 319 m2, bbox fill 0.91.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.88, footprint 4.62.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.0.

Verdict: PASS (mean 4.0, footprint fit 4.62); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
