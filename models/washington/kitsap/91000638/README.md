---
nrhp_ref: '91000638'
nrhp_refs_all:
- '91000638'
name: US Post Office--Bremerton Main
state: washington
county: Kitsap
county_slug: kitsap
city: Bremerton
address: 602 Pacific Ave.
gers_id: f0f82958-789c-42c2-99c0-c3df10d039fd
status: finished
publishable: true
held_reason: null
lon: -122.6265639
lat: 47.5676158
eave_height_m: 3.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000638
quality:
  verdict: finished
  score: 4.1
  mean: 4.1
  footprint_fit: 5.0
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 5.0
    mean: 4.1
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/kitsap/index.yaml
---

# 91000638 — US Post Office--Bremerton Main

602 Pacific Ave., Bremerton, Kitsap County, Washington.

Status **finished**. GERS `f0f82958-789c-42c2-99c0-c3df10d039fd` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -122.6265639, 47.5676158. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: The Bremerton Main Post Office is a one-story building on a raised basement platform. Steel framing pro- vides structural support for the main floor and roof. The walls are common brick with an exterior of red face brick in Common bond (the exposed basement and main floor walls are divided by a broad sandstone water table course). Nine flat-arched bays divide the facade, including the centered entry bay. Other than Ionic pilasters articulating the entry bay and a pedimented para- pet, the facade is nominally embellished.
- Specified form: 1 stories, hip roof, brick walls, eave 3.0 m, peak 7.2 m, features ['marquee', 'storefront', 'columns'].
- Footprint local 34.5x24.4 m, area 843 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (hip roof, 1 stories).
2. Identity: regular front/side openings, door/steps, marquee, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.98, footprint 5.0.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.1.

Verdict: PASS (mean 4.1, footprint fit 5.0); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
