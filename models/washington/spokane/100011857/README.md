---
nrhp_ref: '100011857'
nrhp_refs_all:
- '100011857'
name: Hotel Collins
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 701-705-1/2 West Second Avenue (202-212 South Wall Street)
gers_id: 3fe63a3d-5cef-49cd-b1ab-ee3d91258957
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen\
  \ elevations inferred plain; ornament simplified"
lon: -117.4223215
lat: 47.6542343
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011857
quality:
  verdict: held
  score: 3.29
  mean: 3.29
  footprint_fit: 4.7
  scores:
    massing: 3.0
    openings: 3.1
    features: 2.95
    materials: 2.7
    footprint: 4.7
    mean: 3.29
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 100011857 — Hotel Collins

701-705-1/2 West Second Avenue (202-212 South Wall Street), Spokane, Spokane County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen elevations inferred plain; ornament simplified. GERS `3fe63a3d-5cef-49cd-b1ab-ee3d91258957` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4223215, 47.6542343. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 2.0 stories, gable_x roof, clapboard walls, eave 6.0 m, peak 9.4 m, features [].
- Footprint local 43.1x16.3 m, area 652 m2, bbox fill 0.93.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 2.0 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.1, footprint 4.7.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.22.
6. Secondary elevations + frieze; re-judge mean 3.29, ships held with quality noted.
Verdict: HELD (mean 3.29, footprint fit 4.7); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
