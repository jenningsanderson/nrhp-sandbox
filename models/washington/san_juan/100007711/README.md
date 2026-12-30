---
nrhp_ref: '100007711'
nrhp_refs_all:
- '100007711'
name: Center School
state: washington
county: San Juan
county_slug: san_juan
city: Lopez Island
address: 452 Richardson Rd.
gers_id: a492ce8a-3691-410c-bf19-3b14700470d6
status: held
publishable: false
held_reason: "Nomination text not digitized; form inferred from footprint/Overture/name\
  \ \u2014 text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen\
  \ elevations inferred plain; ornament simplified"
lon: -122.9031755
lat: 48.4675958
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007711.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007711.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007711
quality:
  verdict: held
  score: 3.24
  mean: 3.24
  footprint_fit: 4.45
  scores:
    massing: 3.0
    openings: 3.1
    features: 2.95
    materials: 2.7
    footprint: 4.45
    mean: 3.24
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/san_juan/index.yaml
---

# 100007711 — Center School

452 Richardson Rd., Lopez Island, San Juan County, Washington.

Status **held** — held: Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap; Nomination photos not digitized; not photo-reviewed; Unseen elevations inferred plain; ornament simplified. GERS `a492ce8a-3691-410c-bf19-3b14700470d6` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.9031755, 48.4675958. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Nomination Text PDF not digitized (NPS placeholder); labelled, form from footprint/Overture/name.
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: 
- Specified form: 2.0 stories, hip roof, clapboard walls, eave 6.0 m, peak 9.2 m, features [].
- Footprint local 18.2x17.9 m, area 281 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.0 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: clapboard texture, foundation. Judge (same-agent) scores mean 3.05, footprint 4.45.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.17.
6. Secondary elevations + frieze; re-judge mean 3.24, ships held with quality noted.
Verdict: HELD (mean 3.24, footprint fit 4.45); ships with quality noted.

## Gaps
- Nomination text not digitized; form inferred from footprint/Overture/name — text-only gap
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
