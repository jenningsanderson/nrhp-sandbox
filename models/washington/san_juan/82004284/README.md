---
nrhp_ref: '82004284'
nrhp_refs_all:
- '82004284'
name: Orcas Hotel
state: washington
county: San Juan
county_slug: san_juan
city: Orcas
address: In Orcas
gers_id: aaaa3010-1f09-40b1-a56d-b61f54697640
status: finished
publishable: true
held_reason: null
lon: -122.9448152
lat: 48.5981886
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004284.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004284.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004284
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
index: models/washington/san_juan/index.yaml
---

# 82004284 — Orcas Hotel

In Orcas, Orcas, San Juan County, Washington.

Status **finished**. GERS `aaaa3010-1f09-40b1-a56d-b61f54697640` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.9448152, 48.5981886. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE The Orcas Hotel Is a prominent feature seen from ferries approaching and departing Orcas Island., one of the major islands in the San Juan archipelago located north of Puget Sound near the boundary with Canadian waters. The principal entrance to the building is on the south facade, which faces the road, the water and the other islands beyond. As originally conceived, the hotel was probably square with intersecting gables. In 1916, a major wing was added to the north facade, which is the rear of the building. This two^story wing, which contains the dining room, extends to the east.
- Specified form: 3 stories, gable_x roof, clapboard walls, eave 10.2 m, peak 14.4 m, features ['porch', 'chimney', 'columns'].
- Footprint local 24.9x24.2 m, area 425 m2, bbox fill 0.71.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 3 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.74, footprint 3.82.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.86.

Verdict: PASS (mean 3.86, footprint fit 3.82); ships with quality noted.

## Gaps
- Footprint fill 0.71 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
