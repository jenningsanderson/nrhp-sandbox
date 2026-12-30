---
nrhp_ref: '100012444'
nrhp_refs_all:
- '100012444'
name: Parkade
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 511 W Main Avenue
gers_id: 20b4907f-b485-40b8-81fb-0bcd3f786cf1
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Large/merged\
  \ footprint 4244 m2; matched building modelled, complex simplification flagged"
lon: -117.4201853
lat: 47.6586269
eave_height_m: 34.0
total_height_m: 34.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012444
quality:
  verdict: held
  score: 3.04
  mean: 3.04
  footprint_fit: 3.46
  scores:
    massing: 3.0
    openings: 3.1
    features: 2.95
    materials: 2.7
    footprint: 3.46
    mean: 3.04
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100012444 — Parkade

511 W Main Avenue, Spokane, Spokane County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Large/merged footprint 4244 m2; matched building modelled, complex simplification flagged. GERS `20b4907f-b485-40b8-81fb-0bcd3f786cf1` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4201853, 47.6586269. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 10 stories, flat roof, brick walls, eave 34.0 m, peak 34.5 m, features ['special'].
- Footprint local 99.5x50.8 m, area 4244 m2, bbox fill 0.84.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 10 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 2.85, footprint 3.46.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 2.97.
6. Secondary elevations + frieze; re-judge mean 3.04, ships held with quality noted.
Verdict: HELD (mean 3.04, footprint fit 3.46); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Large/merged footprint 4244 m2; matched building modelled, complex simplification flagged
- Unseen elevations inferred plain; ornament simplified
