---
nrhp_ref: '82002329'
name: Old Cann Mansion House
state: delaware
county: new_castle
city: Kirkwood
address: DE 71
gers_id: 741ff1f1-6ff6-4482-830a-2effe07cba05
overture_version: 2
status: held
lon: -75.69250096666667
lat: 39.5737974
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002329
anchor:
  lon: -75.69250096666667
  lat: 39.5737974
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000070abc934fec52c060ac6f6072c94340477d48ae51ec52c0642f25dc75c9434004c765dc54ec52c085b69c4b71c9434076b3f5c253ec52c0449f34796fc943400c65975e51ec52c090e854e872c943405a057b5d50ec52c0cc7c073f71c94340070abc934fec52c060ac6f6072c94340
  bbox:
  - -75.6926795
  - 39.5737144
  - -75.692357
  - 39.5739093
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002329 — Old Cann Mansion House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

main block... two-and-a-half story, five-bay, double-pile... Adjoining the main facade to the south is a lower two-and-a-half single-pile wing... Flemish bond brickwork... dormers... moulded wooden cornice... gable roofed; main block standing seam sheet metal, wing corrugated metal... two-story balloon frame addition to the rear... rectangular bay on the north end... centrally located main doorway... four-light transom. Photos 1-5 viewed.

## Match decision

Top candidate, exact name, 4.8 m. Footprint = 22.7x8.4 m facade block (main+wing) + 5.6x7.7 m rear frame ell at north end; split inferred from text/photos. Chosen GERS 741ff1f1-6ff6-4482-830a-2effe07cba05 v2, score 60.2,
dist 4.8 m, area 236.4 m2, Overture height 5.119480609893799,
name 'Old Cann Mansion House', evidence ['dist 4.8m', "name-sim 1.00 'Old Cann Mansion House'"]. NRHP point [-75.69262711399995, 39.57386624800006]
(never the anchor). Anchor = footprint ring vertex-mean
(-75.69250096666667, 39.5737974), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   chimneys/dormers/porches as documented.

Heights: eave 6.8 m, total 10.0 m. Main eave 6.8/ridge 9.6 m (2.5 story), wing eave 5.9, chimneys 10.0 m from Photo 1 proportions; Overture height 5.12 m is below ridge, not total.

## Uncertainties

Main/wing split at u=-4.5 inferred; wing depth in footprint equals main despite 'single-pile'; damaged south lean-to omitted; anchor unverified. Unseen elevations follow the documented bay rhythm.

## Stage 5 fix (judge HELD 3.1)

Moved the two-story balloon-frame ell from the SE facade side (v<0, where it
obscured the centre door) to the rear (v 8.19–15.88, opposite the facade, per
Photo 4), recoloured it weatherboard (pale trim material, gable included)
against the Flemish-bond brick main block, and cut the south wing to
single-pile depth (v −0.24–4.3, 4.5 m; roof, rear/end openings, cornice and
water-table bands, and wing chimney adjusted to match). Main rear windows now
sit clear of the ell. Note: ell/wing now depart from the L-shaped footprint's
SE protrusion, which the judge identified as the misplaced ell. Regression
check: facade five-bay rhythm and centre door unobscured in render, no added
complexity. `candidate.gltf` = `rounds/stage-5.gltf` (cmp-verified).

## Judge reviews

# Judge — 82002329 Old Cann Mansion House (separate critical judge, NJ13)

Final scores: 3.0/3.5/3.0/3.0/3.0 = 3.1
Verdict: HELD
Largest discrepancy: The two-story balloon-frame rear ell is built on the facade side (v<0, in front of the SE facade, obscuring the centre door) instead of the rear, and is brick-coloured rather than weatherboard.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct building — exact name match 4.8 m away; footprint is the main+wing facade block plus ell, but the ell's placement in the model contradicts Photo 4 (rear ell facing northeast).
Justification: Main 2.5-story five-bay block, lower south wing, four dormers, cornice/water-table bands, centre door and north-end rectangular bay are present and bay rhythm is regular. However the wing is modelled full double-pile depth (8.4 m, same as main) despite the text's single-pile wing, the cut-shingle bay is a plain dark box, and the misplaced brick ell breaks both massing and materials (Flemish-bond brick facade vs weatherboard ell not distinguished). Fix ell side/material and wing depth before pass.

## Re-judge — stage 5 (separate judge, NR11)

Re-judge scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Rear ell is now on the correct rear side in weatherboard, but it extends beyond the footprint while the footprint's SE protrusion sits empty, and the north-end bay remains a plain dark box without the cut-shingle pattern of Photo 5.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct building — exact name match 4.8 m away; main+wing facade block anchored on footprint.
Justification: Stage-5 fix verified in render (candidate = stage-5.gltf): balloon-frame ell moved off the SE facade to the rear (Photo 4), recoloured pale weatherboard (trim palette) against the Flemish-bond brick palette [0.58,0.36,0.28] with grey metal roofs, and the south wing cut to single-pile 4.5 m depth. Five-bay facade rhythm and centre door are now unobscured, four dormers and cornice/water-table bands regular — no regression vs stage 3. Held below pass because dormers lack the documented pilaster/segmental-arch form, the cut-shingle bay is unpatterned, doorway transom/architrave detail is absent, and the relocated ell/trimmed wing depart from the L footprint outline.
