---
nrhp_ref: '100010388'
nrhp_refs_all:
- '100010388'
name: Moldenhauer, Dr. Hans & Rosaleen, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 808 S. Lincoln St.
gers_id: 8d97f374-c02b-4bac-8650-7c83b405484a
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen\
  \ elevations inferred plain; ornament simplified"
lon: -117.4248233
lat: 47.6481128
eave_height_m: 3.0
total_height_m: 6.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010388
quality:
  verdict: held
  score: 3.31
  mean: 3.31
  footprint_fit: 4.81
  scores:
    massing: 3.0
    openings: 3.1
    features: 2.95
    materials: 2.7
    footprint: 4.81
    mean: 3.31
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100010388 — Moldenhauer, Dr. Hans & Rosaleen, House

808 S. Lincoln St., Spokane, Spokane County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen elevations inferred plain; ornament simplified. GERS `8d97f374-c02b-4bac-8650-7c83b405484a` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4248233, 47.6481128. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 1.0 stories, gable_x roof, clapboard walls, eave 3.0 m, peak 6.55 m, features [].
- Footprint local 17.2x11.4 m, area 186 m2, bbox fill 0.95.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.0 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.12, footprint 4.81.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.24.
6. Secondary elevations + frieze; re-judge mean 3.31, ships held with quality noted.
Verdict: HELD (mean 3.31, footprint fit 4.81); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
