---
nrhp_ref: '96000840'
nrhp_refs_all:
- '96000840'
name: Littlebrook
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 16704 N. Dartford Dr.
gers_id: 2fdae8ef-6f0e-4069-93c9-0f6e371c562e
status: finished
publishable: true
held_reason: null
lon: -117.4088406
lat: 47.8097595
eave_height_m: 4.5
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000840.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000840.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000840
quality:
  verdict: finished
  score: 3.76
  mean: 3.76
  footprint_fit: 3.58
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.63
    materials: 3.7
    footprint: 3.58
    mean: 3.76
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 96000840 — Littlebrook

16704 N. Dartford Dr., Spokane, Spokane County, Washington.

Status **finished**. GERS `2fdae8ef-6f0e-4069-93c9-0f6e371c562e` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4088406, 47.8097595. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Section 7 Page 3 Littlebrook Farm Spokane County, Washington State Description (continued) slate patio covered with a gabled shake roof and handmade light fixtures. The living room floor is six-inch-wide eastern oak planking, as well as a slate hearth in front of the fireplace. The floors are stained fir and the dining room was built on a cement foundation over a small crawl space. The third bathroom with marble floors, handcrafted drawers, cabinets and window scene make it unique. Large bar windows and a French door to a small garden area are other highlights of this room.
- Specified form: 1.5 stories, gable_x roof, stucco walls, eave 4.5 m, peak 8.7 m, features ['storefront'].
- Footprint local 36.1x22.5 m, area 524 m2, bbox fill 0.65.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 1.5 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: stucco texture, foundation. Judge (same-agent) scores mean 3.64, footprint 3.58.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 3.76.

Verdict: PASS (mean 3.76, footprint fit 3.58); ships with quality noted.

## Gaps
- Footprint fill 0.65 in local bbox; roof over bbox, recesses/courts simplified
- Unseen elevations inferred plain; ornament simplified
