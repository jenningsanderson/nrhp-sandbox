---
nrhp_ref: '89000211'
nrhp_refs_all:
- '89000211'
name: Binkley, J. W., House
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 628 S. Maple
gers_id: 46fe75f8-98f8-4402-875a-a4084806ec35
status: finished
publishable: true
held_reason: null
lon: -117.4359841
lat: 47.6496652
eave_height_m: 7.5
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000211
quality:
  verdict: finished
  score: 4.06
  mean: 4.06
  footprint_fit: 4.57
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.57
    mean: 4.06
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 89000211 — Binkley, J. W., House

628 S. Maple, Spokane, Spokane County, Washington.

Status **finished**. GERS `46fe75f8-98f8-4402-875a-a4084806ec35` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4359841, 47.6496652. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Binkley House is a two-and-one half story wood frame structure built sometime after 1889 and characterized by multiple gabled and hipped roofs, irregular massing, and shingled and clapboard siding. The Binkley House is built on a cross-gable plan, with a variety of gabled bays projecting from the central cube. The house rests on a basalt foundation, and is alternately sided with clapboards on the first and second stories, and shingles in the large band between the stories and in the gable ends. The roof is steeply pitched, sided with composition shingles, and has boxed eaves. Three brick chimneys rise against the outside of the house on the south (rear) and west side elevations.
- Specified form: 2.5 stories, hip roof, clapboard walls, eave 7.5 m, peak 10.7 m, features ['porch', 'dormers', 'chimney', 'balcony', 'columns'].
- Footprint local 13.2x16.2 m, area 190 m2, bbox fill 0.89.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2.5 stories).
2. Identity: regular front/side openings, door/steps, porch.
3. Materials + refinement: clapboard texture, foundation, dormers, chimney. Judge (same-agent) scores mean 3.94, footprint 4.57.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 4.06.

Verdict: PASS (mean 4.06, footprint fit 4.57); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
