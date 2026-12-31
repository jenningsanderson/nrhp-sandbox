---
nrhp_ref: '83002343'
name: Kelley, Marion and Julia, House
state: idaho
county: jerome
city: Hazelton
address: 450 4th St., E.
gers_id: a5febd49-d344-41a0-b26c-a06038bbd057
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.133515
lat: 42.5920695
eave_height_m: 3.0
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002343
sculpt: sculpt.py
anchor:
  lon: -114.133515
  lat: 42.5920695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000361fd7868a885cc092e86514cb4b45400b24287e8c885cc092e86514cb4b45400b24287e8c885cc0f48c7dc9c64b4540361fd7868a885cc0f48c7dc9c64b4540361fd7868a885cc092e86514cb4b4540
  bbox:
  - -114.133575
  - 42.592004
  - -114.133455
  - 42.592135
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002343 — Kelley, Marion and Julia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story 27x37ft lava-rock bungalow, shallow shingled gable roof wide exposed eaves, full porch approx 9ft wide inset across gable facade, decorative shingle bands in gables above one-story stone walls, plain frieze, double bargeboard, two-pane double-hung window centered front and rear gables, low stone porch side walls centered entrance, battered stone piers, square wooden battered columns, semi-arcaded porch trim, light reddish-brown rubble sand mortar. Photo from northwest: inset porch, single attic sash, stone piers.

## Match decision

Nearest outline 186m2 merged rejected; chosen 142m2/9.8x14.5m at 29.2m is house-sized but identity unproven by address, so unsure-match; documented 8.2x11.3m inset, remainder demoted to low plinth. Chosen a5febd49-d344-41a0-b26c-a06038bbd057 v4 score 10.8, dist 29.2 m,
area 142.4 m2. Anchor = footprint ring vertex-mean (-114.1335150, 42.5920695),
never the NRHP point (-114.13312698699997, 42.59190030700006).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.0 m / total 5.6 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/2/1/3/2 = 2.00
Verdict: HELD
Largest discrepancy: The documented full inset porch across the gable facade — piers, columns, low stone walls and centred entrance — is entirely absent, leaving a blank stone gable wall.
footprintProblem: unsure-match

Photo/Section 7: 27x37 ft bungalow, shallow gable, decorative shingle gable bands, single attic sash, inset porch. Model is a steep-roofed stone box with side windows and attic sash only; identity rests on a house-sized outline 29.2 m from the point, unproven by address.

Fix round (stage-5): full inset porch opened across gable facade (main wall recessed, side returns, low stone front walls with centre entrance gap, battered piers/columns, semi-arcaded trim beam), decorative shingle gable bands with seated attic sash; identity cap (unsure-match) remains, no identity evidence fabricated; panelized, proud openings.

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity still rests on a house-sized outline 29.2 m from the point, and the cream gable with thin band bars does not read as decorative shingle bands.
footprintProblem: unsure-match

Stage-5 fix visible: full inset porch now opens across the gable facade with recessed main wall, side returns, low stone front walls, centre entrance gap, piers/columns and trim beam, plus seated attic sash. Side sash and stone walls are present with no regression, but the unsure-match cap remains and gable material is weak.
