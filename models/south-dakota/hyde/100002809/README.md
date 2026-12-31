---
nrhp_ref: '100002809'
name: Hyde County Memorial Auditorium
state: south-dakota
county: Hyde
city: Highmore
address: 200 2nd St SW
gers_id: 4f6d5def-626f-4f70-88cd-92681988460a
status: finished
held_reason: null
footprint_problem: merged
lon: -99.4428801625
lat: 44.5195709375
eave_height_m: 8.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002809
sculpt: sculpt.py
anchor:
  lon: -99.4428801625
  lat: 44.5195709375
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json top candidate)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000b180536955dc58c031314c5c7d424640daff006b55dc58c0ad0441367f4246407080f4a853dc58c06c43c5387f424640769cecb053dc58c09cea7f6f894246405ac3a0a75cdc58c0ba313d61894246401e0714a05cdc58c095c2723a7f424640b48707de5adc58c05401f73c7f4246408a085adc5adc58c061b5e8537d424640b180536955dc58c031314c5c7d424640
  bbox: [-99.4431552, 44.5194497, -99.4426062, 44.5198192]
quality:
  verdict: PASS
  score: 3.50
  footprint_fit: 4.0
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.0
  materials: 3.5
  held_reason: null
  review_status: independent judge 8ee955c5-1ec5-4088-a2d0-be4f69180e1d 2026-12-31 (stage 3, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 100002809 - Hyde County Memorial Auditorium

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3; `rounds/stage-{1,2,3}.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth 90) and visually compared with nomination photos/text. No generic generator, no photo textures. Status: **finished** (PASS, mean 3.50, independent judge 2026-12-31, see JUDGE.md), publishable true.

## Evidence

NPS Text PDF Section 7 read; Photos PDF not digitized, photos embedded in Text PDF viewed (south facade). 1951 Art Deco/Moderne two-story brick auditorium, front-gable (south) stepped parapet with concrete cap, HYDE COUNTY MEMORIAL AUDITORIUM letters, engaged pilasters with flagstaffs, full-width one-story south lobby with modern shallow metal gable cap (maroon), paired entrances + glass-block windows, one-story E/W wings five bays with glass-block/aluminum windows, exterior brick chimney NE, tar/rubber roof, short parapets.

## Match decision

Top candidate accepted: point-in-footprint + polygon-overlap 1.00, score 120.0, 43.6x40.8 m outline with narrower south lobby projection exactly as described; outline merges two-story hall, one-story E/W wings and south lobby, subdivided inside. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point. Candidate score 120.0, distance 0.0 m, area 1670 m2, evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint'].

## Stages

1 Massing: principal volumes/roofs inside the footprint envelope. 2 Openings/features: documented doors/windows and identity features. 3 Materials/refinement: foundation/trim/sign bands and palette. Form: Red-brick hall: stepped south gable parapet (eave 8.6, apex 11.6 m), maroon-capped south lobby, one-story side wings, pilasters/flagstaffs, NE chimney.

## Gaps / unmodelled

Wing/hall split inside merged outline inferred from facade photo; lettering as sign band only; Overture height 4.67 m disregarded as wing height.

## Judge (2026-12-31, independent, agent 8ee955c5-1ec5-4088-a2d0-be4f69180e1d)

Scores massing/roof 3.5, openings/bays 3.5, features 3.0, materials 3.5, footprint fit 4.0; mean 3.50; verdict **PASS**. Largest discrepancy: Stepped parapet is three coarse filled slabs with a plain white lettering band (no letters, no Deco vertical strips) and pilasters/flagstaffs are thin sticks rising above total height; lobby decorative brick band renders maroon and hall/wings uniform red-brown vs mixed red/yellow/dark brick. Full review + fixes in JUDGE.md.
