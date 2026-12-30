---
nrhp_ref: '13001000'
nrhp_refs_all:
- '13001000'
name: Ridpath Hotel
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 515 W. Sprague Ave.
gers_id: c1ad78aa-6237-434e-8d38-89b1eb2846c6
status: finished
publishable: true
held_reason: null
lon: -117.4202547
lat: 47.6568599
eave_height_m: 40.8
total_height_m: 41.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001000.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001000.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001000
quality:
  verdict: finished
  score: 3.73
  mean: 3.73
  footprint_fit: 4.99
  scores:
    massing: 3.55
    openings: 3.35
    features: 3.54
    materials: 3.2
    footprint: 4.99
    mean: 3.73
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 13001000 — Ridpath Hotel

515 W. Sprague Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `c1ad78aa-6237-434e-8d38-89b1eb2846c6` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4202547, 47.6568599. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF not digitized; not photo-reviewed, text-only.
- S7 excerpt: Describe the historic and current physical appearance of the property. Begin with a summary paragraph that briefly describes the general characteristics of the property, such as its location, setting, size, and significant features. The hotel is comprised of two historic buildings: a tall multi-story, International-style, brick- veneered, steel-reinforced, high-rise tower built and completed in 1952, and an attached four-story brick masonry construction commercial building built in 1905. The 1952 building is commonly called the Ridpath Hotel "tower" while the attached 1905 building is called the Ridpath Hotel "east wing." Together, the buildings originally contained more than 300 furnished hotel guest rooms, lobby and lounge, cocktail and dining rooms, meeting/convention rooms, commercial shop/store space, a drive-in parking lobby, and a below-ground drive- in parking garage for 100 cars
- Specified form: 12 stories, flat roof, brick walls, eave 40.8 m, peak 41.3 m, features ['tower', 'storefront', 'columns'].
- Footprint local 47.5x30.1 m, area 1426 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 12 stories).
2. Identity: regular front/side openings, door/steps, tower/steeple, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.61, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.73.

Verdict: PASS (mean 3.73, footprint fit 4.99); ships with quality noted.

## Gaps
- Nomination photos not digitized; not photo-reviewed
- Unseen elevations inferred plain; ornament simplified
