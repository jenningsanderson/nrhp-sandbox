---
nrhp_ref: '91000654'
nrhp_refs_all:
- '91000654'
name: US Post Office--Raymond Main
state: washington
county: Pacific
county_slug: pacific
city: Raymond
address: 406 Duryea St.
gers_id: 769599f0-cb9f-4e4a-b21d-bede95514250
status: finished
publishable: true
held_reason: null
lon: -123.7318768
lat: 46.6863183
eave_height_m: 3.0
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000654
quality:
  verdict: finished
  score: 4.01
  mean: 4.01
  footprint_fit: 4.42
  scores:
    massing: 4.1
    openings: 3.8
    features: 4.02
    materials: 3.7
    footprint: 4.42
    mean: 4.01
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/pacific/index.yaml
---

# 91000654 — US Post Office--Raymond Main

406 Duryea St., Raymond, Pacific County, Washington.

Status **finished**. GERS `769599f0-cb9f-4e4a-b21d-bede95514250` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -123.7318768, 46.6863183. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Raymond Main Post Office is a one-story red brick building which rests upon a raised basement platform. The building's structure consists of reinforced concrete foot­ ings, basement, and floor slab, steel framing, and brick walls. Five bays divide the facade—two flat- arched window bays and a centered, round-arched entry bay. A copper-clad hipped roof topped with a square wooden cupola covers the front portion of the building. The rear portion is covered by a flat built-up tar composition roof.
- Specified form: 1 stories, flat roof, brick walls, eave 3.0 m, peak 3.5 m, features ['cupola', 'marquee', 'storefront', 'arch'].
- Footprint local 32.3x19.1 m, area 528 m2, bbox fill 0.85.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 1 stories).
2. Identity: regular front/side openings, door/steps, marquee, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.89, footprint 4.42.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.01.

Verdict: PASS (mean 4.01, footprint fit 4.42); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
