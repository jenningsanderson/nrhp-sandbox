---
nrhp_ref: '77001343'
nrhp_refs_all:
- '77001343'
name: Thorp Mill
state: washington
county: Kittitas
county_slug: kittitas
city: Thorp
address: Thorp Highway off U.S. 10
gers_id: 0fa214cb-60d2-4232-9033-2d0f9cb54fef
status: finished
publishable: true
held_reason: null
lon: -120.6835453
lat: 47.0742762
eave_height_m: 10.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001343
quality:
  verdict: finished
  score: 3.64
  mean: 3.64
  footprint_fit: 3.12
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.5
    materials: 3.7
    footprint: 3.12
    mean: 3.64
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 77001343 — Thorp Mill

Thorp Highway off U.S. 10, Thorp, Kittitas County, Washington.

Status **finished**. GERS `0fa214cb-60d2-4232-9033-2d0f9cb54fef` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.6835453, 47.0742762. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE The Thorp Mill is a three-story, timber-framed structure located in the village of Thorp, nine miles northwest of Ellensburg, Washington. On the opposite side of the ditch are the remains of a sawmill constructed c. 1879. Its heavy braced frame is of hewn timbers with pegged, mortice and tenon joints. The shiplap siding, wood shingled roofing, and interior joists and floorboards were undoubtedly produced in the nearby sawmill. The building's stepped, gabled roofline features a small, centrally-placed, gabled ventilator.
- Specified form: 3 stories, gable_x roof, brick walls, eave 10.2 m, peak 14.4 m, features ['special'].
- Footprint local 34.7x16.9 m, area 311 m2, bbox fill 0.53.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 3 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.52, footprint 3.12.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.64.

Verdict: PASS (mean 3.64, footprint fit 3.12); ships with quality noted.

## Gaps
- Footprint fill 0.53 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
