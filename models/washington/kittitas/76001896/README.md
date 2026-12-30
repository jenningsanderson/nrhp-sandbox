---
nrhp_ref: '76001896'
nrhp_refs_all:
- '76001896'
name: Washington State Normal School Building
state: washington
county: Kittitas
county_slug: kittitas
city: Ellensburg
address: 8th Ave.
gers_id: f47a9691-2652-4284-969a-fcea4c27ada4
status: finished
publishable: true
held_reason: null
lon: -120.5419604
lat: 47.0002888
eave_height_m: 13.6
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001896
quality:
  verdict: finished
  score: 3.98
  mean: 3.98
  footprint_fit: 4.44
  scores:
    massing: 3.8
    openings: 3.8
    features: 4.15
    materials: 3.7
    footprint: 4.44
    mean: 3.98
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kittitas/index.yaml
---

# 76001896 — Washington State Normal School Building

8th Ave., Ellensburg, Kittitas County, Washington.

Status **finished**. GERS `f47a9691-2652-4284-969a-fcea4c27ada4` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -120.5419604, 47.0002888. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE Located in the town of Ellensburg on the campus of Central Washington State College, the Washington State Normal School Building is an imposing, four-story brick structure which currently houses both academic and administrative activities. The block is shady and well-landscaped, with tall trees on Eighth Avenue partially obscuring the facade of the Hall during the summer months. Although the rakish domical vault which once crowned its major, five- story tower has been removed, Barge Hall remains the architectural as well as historical focal point of the campus. Barge Hall is approximately 120 feet by 150 feet in plan, and is characterized by its complex, asymmetrical massing and proliferation of gables and towers. It is of simple brick masonry construction, with interior and exterior bearing walls supporting wooden floor joists.
- Specified form: 4 stories, mansard roof, brick walls, eave 13.6 m, peak 16.2 m, features ['tower', 'dome', 'dormers', 'arch', 'columns'].
- Footprint local 49.5x38.9 m, area 1655 m2, bbox fill 0.86.

## Stages / judge summary
1. Footprint lock + massing (mansard roof, 4 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.86, footprint 4.44.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis; regression-checked regular openings. Re-judge mean 3.98.

Verdict: PASS (mean 3.98, footprint fit 4.44); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
