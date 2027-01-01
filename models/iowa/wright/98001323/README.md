---
nrhp_ref: '98001323'
name: Fillmore Block
state: iowa
county: Wright
city: Dows
address: Jct. of Ellsworth and Garfield
gers_id: 7220d2a0-4c1c-4510-a12e-0423611fd699
status: held
held_reason: "HELD independent re-judge stage-5 mean 3.1: boarded upper windows/bands/finials improved, but north storefronts/central arch/name panel not legible in render viewpoint; footprint 11.9m vs 44ft/13.4m nomination too-small"
lon: -93.500039
lat: 42.6563655
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001323
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: "HELD independent re-judge stage-5 mean 3.1: boarded upper windows/bands/finials improved, but north storefronts/central arch/name panel not legible in render viewpoint; footprint 11.9m vs 44ft/13.4m nomination too-small"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.500039
  lat: 42.6563655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000006000000a0c618b3006057c0a36e0ca606544540ac5791d1016057c00eaf35a506544540c4995fcd016057c0b9814c7cff5345400c699e6dff5f57c077c0d07eff534540f426d071ff5f57c0cdedb9a706544540a0c618b3006057c0a36e0ca606544540
publishable: false
---

# 98001323 - Fillmore Block

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, candidate). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos where digitized. Regular strip-built windows throughout (no bowtie/X), wall `baseColorFactor` set from stage 3. No generic generator, no photo textures. Index/county README are coordinator's; not touched here (only this building directory). Status **HELD** (same-agent second pass mean 3.4, not independent).

## Evidence

Fillmore Block, Dows (98001323). Evidence: nomination Sec.7 + Photos viewed. 1894-95 two-story 44x80ft brick/terra-cotta Romanesque, limestone foundation, 13ft ceilings both floors, flat roof slight pitch rear, north front two 10x10ft divided storefronts, central arched stone/brick/terra-cotta entrance to double store + stair, six 5x10ft north upper windows, 13 upper windows E/S/W 8x4ft, south 4 windows+2 doors ground, east 2 doors+display. Centre parapet removed 1920s, finials lowered symmetrical. Photo1 north front pilasters/finials/name panel; photo2 long side boarded upper. Footprint named Fillmore Block 11.9x24.2m vs 13.4x24.4m nomination: too-small width. Origin=vertex-mean.

## Match decision / footprintProblem

footprintProblem: **too-small**. HELD same-agent second pass pending independent judge; footprint 11.9m wide vs 44ft/13.4m nomination. FOOTPRINTS in sculpt.py carries gersId/version/outline above; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows/storefronts at nomination bay counts.
3. Materials/refinement: parapet/cornice/bands, foundation, sign/awning/bracket detail. Candidate = stage 3.

## Palette / heights

Two-story 44x80ft brick, flat roof, north front central arched entry, two storefronts, six upper windows. Eave 8.6 m, total 9.6 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Footprint width 11.9m vs 44ft (13.4m) nomination; boarded upper windows modelled as sash; terra-cotta detail token.
- Independent judge still owed; scores below are same-agent second pass, labelled as such, not fabricated as independent.

## Same-agent second pass (2026-12-31, not independent)

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0; mean 3.4. Verdict HELD (pass bar mean>=3.5, no category <3, footprint>=3; plus match/coordinator issues above). Largest discrepancy: Footprint width 11.9m vs 44ft (13.4m) nomination; boarded upper windows modelled as sash; terra-cotta detail token. Regression/detail: regular window rhythm checked in render, no irregular overlapping openings; silhouette features checked against nomination/photos where available. Full text in `JUDGE.md`.

## Stage 5 fix (2026-12-31, held pending re-judge)

Candidate = `rounds/stage-5.gltf` (= `candidate.gltf`, no-arg `sculpt.py`). North front made legible: enlarged central arch + double door, divided storefronts with piers/mullions/bulkheads, raised FILLMORE BLOCK name panel with letter ticks, terra-cotta corbel band; six north + long-side/south upper windows now boarded per photos (were sash). Footprint still too-small (11.9 m vs 44 ft/13.4 m nomination). Status remains **held**, publishable false, pending independent re-judge of stage 5; stage-3 judge scores above are unchanged/not re-scored.
