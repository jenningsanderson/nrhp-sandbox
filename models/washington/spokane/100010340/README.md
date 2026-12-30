---
nrhp_ref: '100010340'
nrhp_refs_all:
- '100010340'
name: "American Legion Cenotaph \u2013 Riverside Park Cemetery"
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 508 N Government Way
gers_id: 3108626b-c2ff-4da6-8394-db09e14f6a9d
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Structure/object,\
  \ not a building; sculpted as listed form, held"
lon: -117.466146
lat: 47.6606575
eave_height_m: 3.0
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010340
quality:
  verdict: held
  score: 2.86
  mean: 2.86
  footprint_fit: 2.4
  scores:
    massing: 3.0
    openings: 3.1
    features: 3.08
    materials: 2.7
    footprint: 2.4
    mean: 2.86
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100010340 — American Legion Cenotaph – Riverside Park Cemetery

508 N Government Way, Spokane, Spokane County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Structure/object, not a building; sculpted as listed form, held. GERS `3108626b-c2ff-4da6-8394-db09e14f6a9d` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4661460, 47.6606575. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 1 stories, flat roof, clapboard walls, eave 3.0 m, peak 3.5 m, features ['storefront', 'special'].
- Footprint local 14.8x10.0 m, area 147 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 2.67, footprint 2.4.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 2.79.
6. Secondary elevations + frieze; re-judge mean 2.86, ships held with quality noted.
Verdict: HELD (mean 2.86, footprint fit 2.4); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Structure/object, not a building; sculpted as listed form, held
- Unseen elevations inferred plain; ornament simplified
