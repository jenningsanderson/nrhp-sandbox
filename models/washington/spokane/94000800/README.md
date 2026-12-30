---
nrhp_ref: '94000800'
nrhp_refs_all:
- '94000800'
name: Spokane Club Building--Legion Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 108 N. Washington St.
gers_id: dce13186-119a-426b-a817-48a605fa543e
status: finished
publishable: true
held_reason: null
lon: -117.417774
lat: 47.6582906
eave_height_m: 17.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000800.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000800.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000800
quality:
  verdict: finished
  score: 4.15
  mean: 4.15
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 5.0
    mean: 4.15
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 94000800 — Spokane Club Building--Legion Building

108 N. Washington St., Spokane, Spokane County, Washington.

Status **finished**. GERS `dce13186-119a-426b-a817-48a605fa543e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4177740, 47.6582906. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Description The Legion Building is a five story buff-colored brick and sandstone building, with terra cotta detailing. The building's symmetrical west facade, centered on the main entry, is along Washington Street. Its seven- bay south facade, also symmetrical, fronts on Riverside Avenue. Rusticated sandstone blocks (painted) face the first and second stories, while the third, forth, and fifth stories are faced with buff-colored brick. Creme-colored terra cotta balconies, window heads and sills, belt courses, and entablature richly embellish the brick field.
- Specified form: 5 stories, flat roof, brick walls, eave 17.0 m, peak 17.5 m, features ['dormers', 'chimney', 'balcony', 'arch', 'columns'].
- Footprint local 43.8x18.7 m, area 819 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 5 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 4.03, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.15.

Verdict: PASS (mean 4.15, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
