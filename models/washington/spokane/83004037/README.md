---
nrhp_ref: '83004037'
nrhp_refs_all:
- '83004037'
name: Hutton Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 9 S. Washington St.
gers_id: 7b715daf-9e8b-42e3-adfa-bebe165660b2
status: finished
publishable: true
held_reason: null
lon: -117.4177265
lat: 47.6569115
eave_height_m: 23.8
total_height_m: 24.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004037
quality:
  verdict: finished
  score: 4.05
  mean: 4.05
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 5.0
    mean: 4.05
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 83004037 — Hutton Building

9 S. Washington St., Spokane, Spokane County, Washington.

Status **finished**. GERS `7b715daf-9e8b-42e3-adfa-bebe165660b2` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4177265, 47.6569115. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Hutton Building is a 7-story buff brick building with sandstone trim built in the Neoclassic Revival Style. The ground floor is built to appear as a basi for the upper floors. The next five floors appear as a single block divided into full-height window bays by heavy brick pilasters. The seventh floor maintains the same bay spacing as the second through sixth below it. The corner bays of the building are set off by massive ornamented pilasters and the use of sculptured stone transom panels.
- Specified form: 7 stories, flat roof, brick walls, eave 23.8 m, peak 24.3 m, features ['columns'].
- Footprint local 46.7x22.2 m, area 1038 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 7 stories).
2. Identity: regular front/side openings, door/steps.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.93, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.05.

Verdict: PASS (mean 4.05, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
