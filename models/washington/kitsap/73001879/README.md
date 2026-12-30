---
nrhp_ref: '73001879'
nrhp_refs_all:
- '73001879'
name: Nelson, Charles F., House
state: washington
county: Kitsap
county_slug: kitsap
city: Olalla
address: Corner of Nelson and Crescent Valley Rds.
gers_id: 8fb5040e-91ba-41c1-818f-61bbce0ff22b
status: finished
publishable: true
held_reason: null
lon: -122.5417983
lat: 47.4183447
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001879.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001879.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001879
quality:
  verdict: finished
  score: 3.77
  mean: 3.77
  footprint_fit: 3.1
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 3.1
    mean: 3.77
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kitsap/index.yaml
---

# 73001879 — Nelson, Charles F., House

Corner of Nelson and Crescent Valley Rds., Olalla, Kitsap County, Washington.

Status **finished**. GERS `8fb5040e-91ba-41c1-818f-61bbce0ff22b` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.5417983, 47.4183447. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The 2 1/2 storey house is composed of cedar siding and is painted white. This five-sided steeple has, appropriately enough, five double-hung windows on both the first and second storeys, plus a ball finial on top. Located at the north- east corner and counterbalancing the steeple is a second-storey belvedere, also with a ball finial. The roofs of both the steeple and the belvedere are five-sided, however, the belvedere is considerably larger around the m base. The roof of the cupola, on the otherhand, is entirely round, squatter, and much smaller than either of the other two.
- Specified form: 2 stories, hip roof, clapboard walls, eave 6.6 m, peak 10.0 m, features ['porch', 'tower', 'dormers', 'chimney', 'bay_window'].
- Footprint local 26.3x25.3 m, area 348 m2, bbox fill 0.52.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 3.65, footprint 3.1.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.77.

Verdict: PASS (mean 3.77, footprint fit 3.1); ships with quality noted.

## Gaps
- Footprint fill 0.52 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
