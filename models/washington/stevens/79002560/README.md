---
nrhp_ref: '79002560'
nrhp_refs_all:
- '79002560'
name: McCauley, H. M., House
state: washington
county: Stevens
county_slug: stevens
city: Colville
address: 285 Oak St.
gers_id: 0b3a5ec6-f5e8-4247-aa0d-32b1f1658f8a
status: finished
publishable: true
held_reason: null
lon: -117.9046874
lat: 48.5446769
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002560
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
index: models/washington/stevens/index.yaml
---

# 79002560 — McCauley, H. M., House

285 Oak St., Colville, Stevens County, Washington.

Status **finished**. GERS `0b3a5ec6-f5e8-4247-aa0d-32b1f1658f8a` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.9046874, 48.5446769. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The structure, approximately forty five feet by thirty feet, is situated on a level quarter acre lot in a general business district (banks, stores, offices). The house is a one and a half story square structure with many additional fea- tures that achieve the qualities of irregular massing and interesting details charac- teristic of the Queen Anne style. These features include a hip roof with two ells, a dormer window and a balcony, an open porch decorated by turned posts and bracket and a flared conical shaped roof. The building has a wood frame, a stone and mortar foundation and a partial basement. The exterior of the first story is faced with stretcher bond brick while the dormer and gable ends of the ells are faced with decorative wood shingles.
- Specified form: 1.5 stories, gable_x roof, clapboard walls, eave 4.5 m, peak 8.7 m, features ['porch', 'dormers', 'chimney', 'balcony', 'bay_window'].
- Footprint local 18.8x18.5 m, area 347 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 4.03, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.15.

Verdict: PASS (mean 4.15, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
