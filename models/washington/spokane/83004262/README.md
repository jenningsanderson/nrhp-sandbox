---
nrhp_ref: '83004262'
nrhp_refs_all:
- '83004262'
name: Holley-Mason Building
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: S. 157 Howard
gers_id: 99a75672-a1df-4baa-9adf-fc127bd96cba
status: finished
publishable: true
held_reason: null
lon: -117.4205799
lat: 47.6552041
eave_height_m: 20.4
total_height_m: 20.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004262
quality:
  verdict: finished
  score: 4.0
  mean: 4.0
  footprint_fit: 4.53
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.53
    mean: 4.0
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 83004262 — Holley-Mason Building

S. 157 Howard, Spokane, Spokane County, Washington.

Status **finished**. GERS `99a75672-a1df-4baa-9adf-fc127bd96cba` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4205799, 47.6552041. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: (if known) physical appearance The Holley-Mason Building is a large, six story commercial structure located in downtown Spokane, Washington. The building's internal structure is of reinforced concrete; how- ever, the facades are finished with non-load bearing brick walls. The Howard Avenue ele- vation is beautifully executed with Renaissance-inspired brick and terra cotta details. The Holley-Mason Building was constructed in 1905 and was Spokane's first reinforced concrete building. It is six stories high with a full basement and mezzanine level.
- Specified form: 6 stories, flat roof, brick walls, eave 20.4 m, peak 20.9 m, features ['dormers', 'storefront', 'arch'].
- Footprint local 46.0x42.8 m, area 1741 m2, bbox fill 0.88.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 6 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.88, footprint 4.53.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.0.

Verdict: PASS (mean 4.0, footprint fit 4.53); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
