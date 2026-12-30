---
nrhp_ref: '86000959'
nrhp_refs_all:
- '86000959'
name: Holy Names Academy Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1216 N. Superior St.
gers_id: a5599794-8ae4-43fc-ac99-d1f564be5b09
status: finished
publishable: true
held_reason: null
lon: -117.3924136
lat: 47.6689931
eave_height_m: 13.6
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000959.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000959.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000959
quality:
  verdict: finished
  score: 3.88
  mean: 3.88
  footprint_fit: 3.7
  scores:
    massing: 3.8
    openings: 3.8
    features: 4.4
    materials: 3.7
    footprint: 3.7
    mean: 3.88
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 86000959 — Holy Names Academy Building

1216 N. Superior St., Spokane, Spokane County, Washington.

Status **finished**. GERS `a5599794-8ae4-43fc-ac99-d1f564be5b09` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.3924136, 47.6689931. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) physical appearance Holy Names Academy Building is a four story red brick structure located near the Spokane River in Spokane, Washington. The building, which reflects an eclectic mix of Victorian institutional design, has a U-shaped plan and is constructed of load-bearing masonry walls with an interior structural system of steel columns and wooden beams and joists. The building is composed of a central rectangular block with mansard roof flanked by perpendicular gable roof wings. The central block, built in 1891, was designed by Patrick Donohoe and originally featured a pedimented entry porch and bell towers on both the front (west) facade and the rear. In 1903 when the north and south wings, designed by Preusse and Zittel, were built, the central block was altered considerably to conform with the additions.
- Specified form: 4 stories, mansard roof, brick walls, eave 13.6 m, peak 16.2 m, features ['porch', 'tower', 'dormers', 'balcony', 'storefront', 'arch', 'columns'].
- Footprint local 43.8x54.2 m, area 1599 m2, bbox fill 0.67.

## Stages / judge summary
1. Footprint lock + massing (mansard roof, 4 stories).
2. Identity: regular front/side openings, door/steps, porch, tower/steeple, storefront.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.76, footprint 3.7.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.88.

Verdict: PASS (mean 3.88, footprint fit 3.7); ships with quality noted.

## Gaps
- Footprint fill 0.67 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
