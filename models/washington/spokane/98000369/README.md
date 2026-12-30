---
nrhp_ref: '98000369'
nrhp_refs_all:
- '98000369'
name: Montvale Block
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: 1001-1009 W. First Ave.
gers_id: cf25778e-7826-4255-933b-a3de0d7c02bc
status: finished
publishable: true
held_reason: null
lon: -117.4269017
lat: 47.6563051
eave_height_m: 9.0
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000369
quality:
  verdict: finished
  score: 4.06
  mean: 4.06
  footprint_fit: 4.93
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.76
    materials: 3.7
    footprint: 4.93
    mean: 4.06
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 98000369 — Montvale Block

1001-1009 W. First Ave., Spokane, Spokane County, Washington.

Status **finished**. GERS `cf25778e-7826-4255-933b-a3de0d7c02bc` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4269017, 47.6563051. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Built in 1899, the Montvale Block is one of Spokane's oldest and best-preserved examples of the property type "Single Room Occupancy Hotels" as identified in the National Register Multiple Property Listing (MPL) Single Room Occupancy Hotels in the Central Business District of Spokane, Washington, 1900-1910. The unreinforced red brick building retains excellent upper-level integrity, and meets the registration requirements for SROs established in the MPL. The Montvale Block sets the stage for other West First Avenue SROs built in the early 1900s that form the last remaining unintruded continuous facades of single room occupancy hotels in Spokane. 1997 - Present Appearance and Conditions The Montvale Block is located on Lots 5 and 6, Block 18 in Spokane's Northern Pacific Railroad Addition within the city's central business district. A thick stone foundation of basalt supports the building
- Specified form: 3 stories, flat roof, brick walls, eave 9.0 m, peak 9.5 m, features ['storefront', 'columns'].
- Footprint local 31.2x30.8 m, area 945 m2, bbox fill 0.98.

## Stages / judge summary
1. Footprint lock + massing (flat roof, 3 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice. Judge (same-agent) scores mean 3.94, footprint 4.93.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.06.

Verdict: PASS (mean 4.06, footprint fit 4.93); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
