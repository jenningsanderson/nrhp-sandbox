---
nrhp_ref: '100006068'
nrhp_refs_all:
- '100006068'
name: Dodson Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 218-220 North Bernard St.
gers_id: d0f3b331-a93c-4186-a9e0-fd9c8a3a249b
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen\
  \ elevations inferred plain; ornament simplified"
lon: -117.4156122
lat: 47.6597074
eave_height_m: 13.6
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006068
quality:
  verdict: held
  score: 3.37
  mean: 3.37
  footprint_fit: 4.99
  scores:
    massing: 3.0
    openings: 3.1
    features: 3.08
    materials: 2.7
    footprint: 4.99
    mean: 3.37
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100006068 — Dodson Building

218-220 North Bernard St., Spokane, Spokane County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen elevations inferred plain; ornament simplified. GERS `d0f3b331-a93c-4186-a9e0-fd9c8a3a249b` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4156122, 47.6597074. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 4.0 stories, flat roof, brick walls, eave 13.6 m, peak 14.1 m, features ['storefront'].
- Footprint local 32.5x14.3 m, area 462 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4.0 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.18, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.3.
6. Secondary elevations + frieze; re-judge mean 3.37, ships held with quality noted.
Verdict: HELD (mean 3.37, footprint fit 4.99); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
