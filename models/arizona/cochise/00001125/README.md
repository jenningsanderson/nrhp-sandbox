---
nrhp_ref: '00001125'
name: Douglas, Walter, House
state: arizona
county: cochise
city: Bisbee
address: 201 Cole Ave.
gers_id: dfdc181f-57d7-4d33-b0e1-4a4cc7715ac6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.87754309
lat: 31.4180295
eave_height_m: 9.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001125
sculpt: sculpt.py
anchor:
  lon: -109.87754309
  lat: 31.4180295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005b41d3122b785bc07e309523096b3f407f45c88a2b785bc04e131159ff6a3f4021ea3e0029785bc025c8adeefd6a3f40cda6c8c628785bc034f3e49a026b3f40f76d2d3828785bc08e9a0a4c026b3f4027adaef927785bc0850daa68076b3f405b41d3122b785bc07e309523096b3f40
  bbox:
  - -109.8776576
  - 31.4179372
  - -109.8774399
  - 31.4181082
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001125 — Douglas, Walter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Mission/Spanish Colonial Revival + Craftsman, 3-story stucco-on-cast-concrete house on low hill; tin roof simulating mission tile, broad covered veranda curling around front (east/south) with arched openings and Sullivanesque plaster spandrels, two covered stairways, porte-cochere, arched upper windows, chimneys visible in aerial photos 5/7. Photos 1,3,5-8 viewed.

## Match decision

Chosen GERS `dfdc181f-57d7-4d33-b0e1-4a4cc7715ac6` v1, score 28.2, dist 11.8 m,
area 278.4 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 61.5m2 footprint rejected as far too small for the documented 3-story mansion (ancillary/pergola-scale); chosen 278.4m2 footprint 11.8m away, 18.2x16.7m, size-convergent with main block in aerials. Score 28.2 <34, identity_held.
Anchor = footprint ring vertex-mean (-109.87754309, 31.41802950), never the NRHP point
(-109.87755735699994, 31.418205983000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 18.2×16.7 m on footprint axes
   (u at 170.8°, offset (0.4,1.1) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): broad 3.2m veranda now curls around front and right side with arched spandrel openings, columns, spandrel band, two covered entry stairways and porte-cochere off the side veranda; regular arched upper windows retained. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 9.0 m / total 11.4 m from nomination form and photo proportion.
Wall [0.92, 0.88, 0.8, 1], roof [0.62, 0.32, 0.22, 1], accent [0.35, 0.25, 0.18, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 00001125 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: broad arched veranda curling around east/south front is reduced to a small flat-roofed strip, so the house reads as a plain hip-roof block
footprintProblem: complex

## Critique
Massing/roof: 3-storey stucco block and red mission-tile-simulating hip roof/chimneys are present, but roof dominates and documented porte-cochere/pergola/pool complex is only tokenised. Openings: sparse, irregular upper windows; arched veranda openings and Sullivanesque spandrels absent. Materials palette (pale stucco/red roof) is right; wall texture is not visible in the flat render. Footprint is second-nearest size-convergent (score 28.2), identity remains held.

## Regression/detail check
Window rhythm is irregular rather than the regular arched bays in photos; chimneys present, no signage/statue issue, veranda silhouette is the regression/detail failure.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: veranda now curls around front/side but as segmented flat strips with arches/spandrels barely legible, and the main block still reads as a plain hip-roof box with a blank side wall
footprintProblem: complex

### Critique
Stage-5 veranda, columns, covered stairways and porte-cochere address the stage-3 discrepancy in plan, and pale stucco/red mission-tile palette and chimneys match photos. But arched openings are sparse/irregular on the upper walls, Sullivanesque spandrels and pergola/pool complex remain token/absent, and the second-nearest size-convergent footprint identity is still held.

### Regression/detail check
No complexity without evidence; veranda segmentation is a simplification, not a regression, but window rhythm remains irregular versus the regular arched bays in photos; chimneys present, no signage/statue issue.
