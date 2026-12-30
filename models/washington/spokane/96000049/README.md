---
nrhp_ref: '96000049'
nrhp_refs_all:
- '96000049'
name: Meese, Gustav, Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1727 Sinto Ave.
gers_id: 90241d9e-c2b6-4cff-ab8d-cb72f5270d12
status: finished
publishable: true
held_reason: null
lon: -117.437917
lat: 47.6695435
eave_height_m: 10.2
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000049
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 4.88
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.88
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 96000049 — Meese, Gustav, Building

1727 Sinto Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `90241d9e-c2b6-4cff-ab8d-cb72f5270d12` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4379170, 47.6695435. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Section 7) USDI/NFS NRHP Registration Form Property Name Gustav Meese Washington Broom Factory___________ County and State Spokane WA____________________________ Page _x_ A Property is associated with events that have made a significant contribution to the broad patterns of our history. __ B Property is associated with the lives of persons significant in our past. _x_ C Property embodies the distinctive characteristics of a type, period, or method of construction or represents the work of a master, or possesses high artistic values, or represents a significant and distinguishable entity whose components lack individual distinction. __ D Property has yielded, or is likely to yield, information important in prehistory or history. Criteria Considerations (Mark "x" in all the boxes that apply.) __ A owned by a religious institution or used for religious purposes. __ B removed from its origin
- Specified form: 3 stories, flat roof, clapboard walls, eave 10.2 m, peak 10.7 m, features ['tower', 'storefront'].
- Footprint local 46.1x45.7 m, area 2044 m2, bbox fill 0.97.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, storefront.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.93, footprint 4.88.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 4.88); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
