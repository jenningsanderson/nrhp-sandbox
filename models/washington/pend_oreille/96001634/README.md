---
nrhp_ref: '96001634'
nrhp_refs_all:
- '96001634'
name: United States Border Station
state: washington
county: Pend Oreille
county_slug: pend_oreille
city: Metaline Falls
address: Roughly bounded by WA 31 and the U.S.--Canadian border, Colville National
  Forest
gers_id: 05068b12-f4c8-47e6-b44d-4bad5296af3d
status: finished
publishable: true
held_reason: null
lon: -117.3003489
lat: 48.999618
eave_height_m: 3.0
total_height_m: 5.91
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001634
quality:
  verdict: finished
  score: 4.15
  mean: 4.15
  footprint_fit: 4.99
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.99
    mean: 4.15
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pend_oreille/index.yaml
---

# 96001634 — United States Border Station

Roughly bounded by WA 31 and the U.S.--Canadian border, Colville National Forest, Metaline Falls, Pend Oreille County, Washington.

Status **finished**. GERS `05068b12-f4c8-47e6-b44d-4bad5296af3d` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3003489, 48.9996180. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (Describe the historic and current condition of the property on one or more continuation sheets.) See continuation sheets. USDI/NFS NRHP Registration Form Property Name United States Border Station County and state Pend Orel Me County, Washington Page Applicable National Register Criteria (Hark "x" in one or more boxes for the criteria qualifying the property for National Register listing.) X A Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. X C Property embodies the distinctive characteristics of a type, period, or method of construction __ or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is l
- Specified form: 1 stories, hip roof, brick walls, eave 3.0 m, peak 5.91 m, features ['porch', 'dormers', 'chimney', 'storefront', 'columns', 'special'].
- Footprint local 41.1x6.6 m, area 270 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: brick texture, foundation, dormers, chimney. Judge (same-agent) scores mean 4.03, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.15.

Verdict: PASS (mean 4.15, footprint fit 4.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
