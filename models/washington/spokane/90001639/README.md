---
nrhp_ref: '90001639'
nrhp_refs_all:
- '90001639'
name: Cheney Odd Fellows Hall
state: washington
county: Spokane
county_slug: spokane
city: Cheney
address: 321 First St.
gers_id: 44527ab8-6cea-4d2f-9584-8b4164a6f3d2
status: finished
publishable: true
held_reason: null
lon: -117.5758068
lat: 47.486634
eave_height_m: 6.0
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001639
quality:
  verdict: finished
  score: 4.07
  mean: 4.07
  footprint_fit: 4.98
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.98
    mean: 4.07
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 90001639 — Cheney Odd Fellows Hall

321 First St., Cheney, Spokane County, Washington.

Status **finished**. GERS `44527ab8-6cea-4d2f-9584-8b4164a6f3d2` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.5758068, 47.4866340. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Built in 1904, the Cheney Odd Fellows Hall is a late Victorian commercial block located at the southwest corner of First and F street in the downtown Cheney business district. The hall is located at the southwest end of the four block business district, an area characterized by one and two story brick commercial structures and interspersed with a few vacant lots where historic buildings once stood. The Odd Fellows Hall is a two-story brick building that measures 50 feet along First and 80 feet along F Street. The load-bearing brick walls are reddish brown on the rear and side elevations, and the front facade is faced in beige brick. The front facade of the Odd Fellows is divided into glazed storefront bays on the lower level and a planar brick wall above punctuated by regularly spaced double hung windows and capped by a decorative parapet.
- Specified form: 2 stories, flat roof, brick walls, eave 6.0 m, peak 6.5 m, features ['storefront', 'arch'].
- Footprint local 24.8x15.0 m, area 370 m2, bbox fill 0.99.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 2 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.95, footprint 4.98.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.07.

Verdict: PASS (mean 4.07, footprint fit 4.98); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
