---
nrhp_ref: '73001881'
nrhp_refs_all:
- '73001881'
name: Northwestern Improvement Company Store
state: washington
county: Kittitas
county_slug: kittitas
city: Roslyn
address: 1st St. and Pennsylvania Ave.
gers_id: fe0147f2-23fd-417d-a7b6-5a1487496580
status: finished
publishable: true
held_reason: null
lon: -120.9929083
lat: 47.2236797
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001881
quality:
  verdict: finished
  score: 3.78
  mean: 3.78
  footprint_fit: 3.26
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 3.26
    mean: 3.78
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 73001881 — Northwestern Improvement Company Store

1st St. and Pennsylvania Ave., Roslyn, Kittitas County, Washington.

Status **finished**. GERS `fe0147f2-23fd-417d-a7b6-5a1487496580` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.9929083, 47.2236797. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: . (If known) PHYSICAL APPEARANCE \ The Northwest Improvement Company Store was built in 1889 and is one of the few commercial buildings remaining in Washington from this time. It is in excellent con- dition as it has been in continuous use since being con- structed as a general store by the Northern Pacific Rail- road. It is approximately 284 feet long on the west side, 88 feet wide on the store front (south) and 52 feet wide on the north where the warehouse is combined under the same roof. There are two front entrances, a side entrance and exit, and a rear exit.\ Walls are 12" -15" thick and form the bearing walls for the roof structure. ^The general store portion (southend) con- tains the original wood columns and stamped metal ceilingsS rn There has been no deterioration of the columns or ceiling rn and there has been no disruption of space due to remodeling or addition of interior pa
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['balcony', 'storefront', 'arch', 'columns'].
- Footprint local 64.4x56.6 m, area 2055 m2, bbox fill 0.56.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation. Judge (same-agent) scores mean 3.66, footprint 3.26.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.78.

Verdict: PASS (mean 3.78, footprint fit 3.26); ships with quality noted.

## Gaps
- Footprint fill 0.56 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
