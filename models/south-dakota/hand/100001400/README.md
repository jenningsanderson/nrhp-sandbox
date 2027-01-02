---
nrhp_ref: '100001400'
name: McWhorter, Port and Helen, House
state: south-dakota
county: Hand
city: Miller
address: 426 N. Broadway
gers_id: ae0a9c69-27f4-4c44-abfa-956d8fdf4e7b
status: finished
held_reason: null
lon: -98.9883277
lat: 44.520434425
eave_height_m: 6.3
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001400
sculpt: sculpt.py
anchor:
  lon: -98.9883277
  lat: 44.520434425
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json top candidate)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000ea4f2c0142bf58c0b0bb8ad69b4246404b3327793fbf58c0e67228e89b424640a44d7a843fbf58c0f0facc599f424640436a7f0c42bf58c04f0306499f424640ea4f2c0142bf58c0b0bb8ad69b424640
  bbox: [-98.9884063, 44.5203808, -98.9882491, 44.520488]
quality:
  verdict: PASS
  score: 3.60
  footprint_fit: 3.0
  massing_roof: 4.0
  openings_bays: 3.5
  features: 4.0
  materials: 3.5
  held_reason: null
  review_status: independent judge 8ee955c5-1ec5-4088-a2d0-be4f69180e1d 2026-12-31 (stage 3, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 100001400 - McWhorter, Port and Helen, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3; `rounds/stage-{1,2,3}.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth 135) and visually compared with nomination photos/text. No generic generator, no photo textures. Status: **finished** (PASS, mean 3.60, independent judge 2026-12-31, see JUDGE.md), publishable true.

## Evidence

NPS Text PDF Section 7 read; Photos PDF not digitized, exterior photos embedded in Text PDF viewed (west facade, SW porch, south/rear). Two-story wood-frame Queen Anne free-classic, cross-gabled roof, half-hipped front (SW) porch on Tuscan columns, half-hipped one-story rear (east) component, stone basement, narrow clapboard pale yellow with brown trim, shingled gables (greenish), brick chimney in front-gable ridge, facade west: cottage+ox-eye windows under porch, cottage north, arched gable window; north bumped-out 2nd-floor bay on brackets.

## Match decision

Top candidate accepted: point-in-footprint, score 90.0, 12.5x11.8 m roughly rectangular footprint at SE corner of N Broadway/5th as described; Overture height 5.45 m below ridge (eave-ish). Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point. Candidate score 90.0, distance 0.0 m, area 144 m2, evidence ['point-in-footprint', 'dist 0.0m'].

## Stages

1 Massing: principal volumes/roofs inside the footprint envelope. 2 Openings/features: documented doors/windows and identity features. 3 Materials/refinement: foundation/trim/sign bands and palette. Form: Pale-yellow two-story cross-gabled house (eave 6.3, ridge 9.3 m), SW half-hip porch, east one-story rear wing, chimney, ox-eye window.

## Gaps / unmodelled

Cross-gable split inside rectangular footprint inferred from photos/text; rear depot placed 1988 not modelled.

## Judge (2026-12-31, independent, agent 8ee955c5-1ec5-4088-a2d0-be4f69180e1d)

Scores massing/roof 4.0, openings/bays 3.5, features 4.0, materials 3.5, footprint fit 3.0; mean 3.60; verdict **PASS**. Largest discrepancy: East elevation is under-modelled (2 rear windows vs documented 3 per story) and stage-3 rectangular foundation band floats as an empty outline beyond porch/rear wing; porch projects beyond rectangular footprint and wall colour renders saturated tan rather than pale yellow. Full review + fixes in JUDGE.md.
