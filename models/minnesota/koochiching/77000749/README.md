---
nrhp_ref: '77000749'
name: Koochiching County Courthouse
state: minnesota
county: koochiching
city: International Falls
address: 4th St. and 7th Ave.
gers_id: a90969ac-96bd-4f52-b302-f46d39383d01
overture_version: 1
status: finished
held_reason: null
lon: -93.41052949
lat: 48.6012379
eave_height_m: 12.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000749
sculpt: sculpt.py
anchor:
  lon: -93.41052949
  lat: 48.6012379
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006d42b51c435a57c0b1f1aa18f84c484064c9c111495a57c0f8e52730f84c484022084614495a57c05279e008f74c4840c904fc1a495a57c0cbfd69fef34c4840e662c21e495a57c0434ea95cf24c4840efdbb529435a57c090190346f24c48409cdd5a26435a57c0608f2edbf34c48402b81391f435a57c088307e1af74c48406d42b51c435a57c0b1f1aa18f84c4840
  bbox:
  - -93.4107129
  - 48.6011436
  - -93.4103462
  - 48.6013241
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000749 — Koochiching County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1909-10 three-storey courthouse, central domed cupola: rusticated limestone first floor, red brick 2nd/3rd, stone belt courses, brick quoins, modillion cornice + brick parapet/stone coping; N facade three projecting pavilions, central 2-storey entry with Doric pilasters/broken segmental pediment, recessed 3rd-floor loggia/balustrade, full pediment; S central pavilion Palladian window, E/W central pavilions; cupola four tripartite colonnades, acroteria, dormer portholes. 1975-76 east addition excluded (separate footprint). Photos viewed.

## Match decision

chosen candidate idx0 score 115.0 dist 0.0m area 529.6m2 margin_vs_other 84.4 sources OpenStreetMap name=Koochiching County Courthouse; footprint 27.0x20.0m at 0deg. Anchor = footprint ring vertex-mean (-93.41052949, 48.60123790), never the NRHP point [-93.41058334799999, 48.60125551700003].
Identity: awaiting judge; east addition not modelled (separate candidate footprint).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.0×20.0 m on footprint axes (u at 0°, centre offset -0.0,-0.45), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 12.5 m / total 19.0 m from nomination form and photo proportion.
Palette wall [0.55, 0.28, 0.22, 1] roof [0.35, 0.38, 0.4, 1] accent [0.8, 0.78, 0.7, 1] texture brick.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 77000749 (mn17j, independent judge, not sculptor)

Scores: 3.5/3.5/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: domed cupola is a plain cone on a square drum - no tripartite colonnades, acroteria or dormer portholes - and the broken segmental pediment/full pediment are missing
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Three storeys, projecting central and side pavilions, rusticated limestone first floor (trim band), red brick above, belt courses/cornice band, regular 3-row windows with arched third floor, central door with columns and loggia rail, and Palladian-type arch on the rear all read correctly against the photo; footprint 27x20m rectangle matches the 529.6m2 polygon and named match (score 115). Simplifications: cupola silhouette is conical not domed, quoins/modillions absent, side-pavilion windows sit on the main wall rather than the projections. East addition correctly excluded.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
