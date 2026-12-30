---
nrhp_ref: 03000809
nrhp_refs_all:
- 03000809
name: Barnett, Alonzo and Louise, House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 902 E. Augusta Ave.
gers_id: 49900b34-2236-4f5f-a4dd-853064f65d0e
status: finished
publishable: true
held_reason: null
lon: -117.4254315
lat: 47.6742338
eave_height_m: 5.1
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000809
quality:
  verdict: finished
  score: 4.06
  mean: 4.06
  footprint_fit: 4.54
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.54
    mean: 4.06
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 03000809 — Barnett, Alonzo and Louise, House

902 E. Augusta Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `49900b34-2236-4f5f-a4dd-853064f65d0e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4254315, 47.6742338. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Built in 1903, the Alonzo & Louise Barnett House is located in north central Spokane, Washington on the northwest corner of West Augusta Avenue and North Lincoln Street. The one and one-half story house is the dominant architectural feature of the intersection and is a fine example of the Free Classic Queen Anne style. It is brick masonry and frame construction with a steeply pitched front gable roof, a wrap-around front porch, and a round turret that commands a panoramic view from second-story windows. Typical of the Queen Anne tradition, the exterior planar surfaces of the house are interrupted with a multitude of design details and materials. The Barnett House is one of the best preserved homes in the Mountain View Addition and retains excellent integrity of location, design, materials, workmanship, and association.
- Specified form: 1.5 stories, hip roof, clapboard walls, eave 5.1 m, peak 8.3 m, features ['porch', 'chimney', 'balcony', 'columns', 'bay_window'].
- Footprint local 14.6x17.6 m, area 228 m2, bbox fill 0.88.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, cornice, chimney. Judge (same-agent) scores mean 3.94, footprint 4.54.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.06.

Verdict: PASS (mean 4.06, footprint fit 4.54); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
