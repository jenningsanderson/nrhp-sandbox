---
nrhp_ref: '78002772'
nrhp_refs_all:
- '78002772'
name: Rosario
state: washington
county: San Juan
county_slug: san_juan
city: Orcas Island
address: S of East Sound on Orcas Island
gers_id: 23ff7716-68be-461e-b9d2-858f18dbd96c
status: finished
publishable: true
held_reason: null
lon: -122.8738349
lat: 48.6466394
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002772
quality:
  verdict: finished
  score: 4.12
  mean: 4.12
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.98
    mean: 4.12
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/san_juan/index.yaml
---

# 78002772 — Rosario

S of East Sound on Orcas Island, Orcas Island, San Juan County, Washington.

Status **finished**. GERS `23ff7716-68be-461e-b9d2-858f18dbd96c` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.8738349, 48.6466394. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (IF KNOWN) PHYSICAL APPEARANCE GENERAL STATEMENT Rosario is a partially intact luxury estate on a remote and protected cove on Orcas Island in the San Juan Archipelago, off the coast of Washington. It was developed follow- ing its acquisition in 1905 by renowned ship-builder and one time Seattle mayor, Robert Moran. The foundation for the three-story concrete and frame pertsty!ar main lodge was hewn out of bedrock on a point of land commanding a view of East Sound and the westerly reach of the island beyond. The lodge, its Arts and Crafts, or so-called Mission Style furnishings, and the features of its grounds were designed by Moran himself. At the waterfront core of the 975 acres remaining under single ownership are most of the historic features developed by Moran.
- Specified form: 2 stories, hip roof, brick walls, eave 6.0 m, peak 10.2 m, features ['porch', 'dormers', 'chimney', 'storefront'].
- Footprint local 15.2x10.7 m, area 162 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 2 stories).
2. Identity: regular front/side openings, door/steps, porch, storefront.
3. Materials + refinement: brick texture, foundation, cornice, dormers, chimney. Judge (same-agent) scores mean 4.0, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.12.

Verdict: PASS (mean 4.12, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
