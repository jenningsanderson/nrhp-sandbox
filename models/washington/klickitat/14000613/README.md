---
nrhp_ref: '14000613'
nrhp_refs_all:
- '14000613'
name: Klickitat County Courthouse
state: washington
county: Klickitat
county_slug: klickitat
city: Goldendale
address: 205 S. Columbus Ave.
gers_id: b6a9aba8-7759-4375-81fb-cf01ceabdbc8
status: finished
publishable: true
held_reason: null
lon: -120.8242296
lat: 45.8210506
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000613
quality:
  verdict: finished
  score: 3.53
  mean: 3.53
  footprint_fit: 3.78
  scores:
    massing: 3.55
    openings: 3.55
    features: 3.56
    materials: 3.2
    footprint: 3.78
    mean: 3.53
  iterations: 6
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/klickitat/index.yaml
---

# 14000613 — Klickitat County Courthouse

205 S. Columbus Ave., Goldendale, Klickitat County, Washington.

Status **finished**. GERS `b6a9aba8-7759-4375-81fb-cf01ceabdbc8` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.8242296, 45.8210506. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix, stage-6 secondary detail; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: The courthouse is constructed of reinforced concrete and was finished in 1942. In 1983 a jail addition was constructed at the southwest corner of the lot and attached to the SW corner of the courthouse. The lawn is landscaped with a scattering of deciduous and conifer trees planted along the sidewalks. The two-story courthouse is a classically proportioned building, with a modified rectangular plan. The façade is symmetrical and is highlighted by a full-height entry portal which projects from the main block.
- Specified form: 2 stories, hip roof, brick walls, eave 6.0 m, peak 9.2 m, features ['steeple', 'columns'].
- Footprint local 51.4x51.9 m, area 1850 m2, bbox fill 0.69.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.34, footprint 3.78.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.46.
6. Secondary elevations + frieze; re-judge mean 3.53, ships held with quality noted.
Verdict: PASS (mean 3.53, footprint fit 3.78); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Footprint fill 0.69 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
