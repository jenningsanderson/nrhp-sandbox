---
nrhp_ref: '100010892'
nrhp_refs_all:
- '100010892'
name: Courthouse and Federal Office Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 920 W. Riverside Avenue
gers_id: 6348d757-8494-4449-bb3e-a430160e3bff
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen\
  \ elevations inferred plain; ornament simplified"
lon: -117.4260516
lat: 47.6586238
eave_height_m: 31.31
total_height_m: 31.81
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010892
quality:
  verdict: held
  score: 3.35
  mean: 3.35
  footprint_fit: 5.0
  scores:
    massing: 3.0
    openings: 3.1
    features: 2.95
    materials: 2.7
    footprint: 5.0
    mean: 3.35
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100010892 — Courthouse and Federal Office Building

920 W. Riverside Avenue, Spokane, Spokane County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen elevations inferred plain; ornament simplified. GERS `6348d757-8494-4449-bb3e-a430160e3bff` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4260516, 47.6586238. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 10.0 stories, flat roof, brick walls, eave 31.31 m, peak 31.81 m, features [].
- Footprint local 47.8x47.5 m, area 2269 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 10.0 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.16, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.28.
6. Secondary elevations + frieze; re-judge mean 3.35, ships held with quality noted.
Verdict: HELD (mean 3.35, footprint fit 5.0); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
