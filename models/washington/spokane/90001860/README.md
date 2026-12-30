---
nrhp_ref: '90001860'
nrhp_refs_all:
- '90001860'
name: Lewis & Clark High School
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: W. 521 4th Ave.
gers_id: 6ce034a7-510a-46a8-a94b-7ac3190b32c0
status: finished
publishable: true
held_reason: null
lon: -117.4201015
lat: 47.6519978
eave_height_m: 11.6
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001860
quality:
  verdict: finished
  score: 3.92
  mean: 3.92
  footprint_fit: 3.72
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.28
    materials: 3.7
    footprint: 3.72
    mean: 3.92
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 90001860 — Lewis & Clark High School

W. 521 4th Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `6ce034a7-510a-46a8-a94b-7ac3190b32c0` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4201015, 47.6519978. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Lewis and Clark High School is a four story, brick structure built in 1912 and designed in the Collegiate Gothic style by Spokane architect L. But the setting was compromised with the construction of Interstate 90, an elevated multi-lane highway immediately north of the school, which obscures views of the principal (north) facade. To the south and east are parking lots and two and three story apartment buildings. There is also a basalt retaining wall built prior to 1912 along the front sidewalk. Adjacent to the school on the southeast is a two story brick administration annex (1908), which survived the 1911 fire that destroyed the previous high school on the site, and was incorporated into the 1912 construction and expanded in 1917.
- Specified form: 4 stories, flat roof, brick walls, eave 11.6 m, peak 12.1 m, features ['tower', 'dome', 'chimney', 'balcony', 'arch', 'columns'].
- Footprint local 79.1x72.4 m, area 5179 m2, bbox fill 0.90.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 4 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.8, footprint 3.72.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.92.

Verdict: PASS (mean 3.92, footprint fit 3.72); ships with quality noted.

## Gaps
- Large/merged footprint 5179 m2; matched building modelled, complex simplification flagged
- Unseen elevations inferred plain; ornament simplified
