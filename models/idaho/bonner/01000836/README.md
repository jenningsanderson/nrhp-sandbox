---
nrhp_ref: 01000836
name: Sandpoint Federal Building
state: idaho
county: bonner
city: Sandpoint
address: 419 N. Second Ave.
gers_id: fb0da7af-47bb-4d6a-ae7d-27c4bdaf6341
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.5491785
lat: 48.276918275
eave_height_m: 8.3
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000836.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000836.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000836
sculpt: sculpt.py
anchor:
  lon: -116.5491785
  lat: 48.276918275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000018b325ab22235dc0a4c112b46e23484030f5f3a622235dc0a0bd9fbf752348407b9a385e26235dc0887bd1c375234840a519e65f26235dc0545ada04732348408742ba8e27235dc0e919b105732348401b02918f27235dc0d8fcaebe7023484046faa35e26235dc0433dd8bd70234840dbb97a5f26235dc08c7f44b86e23484018b325ab22235dc0a4c112b46e234840
  bbox:
  - -116.5492896
  - 48.2768159
  - -116.54899
  - 48.2770314
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000836 — Sandpoint Federal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1928 Sandpoint Federal Building: two stories on raised basement, 54x77ft rectangle + one-story west wing 19x27ft and rear sorting room, Spanish Colonial/Italian Renaissance Revival, red-brown brick English bond, terra cotta ornament, arcaded windows, iron balconies, flat roof with red-tile parapet, two full-height pavilions flanking recessed one-story lobby east facade, soldier course with diamond tiles, stucco basement with paired six-pane windows. Photo: brick federal block, arched lobby windows, pavilions, tile parapet, raised entry stairs.

## Match decision

Top candidate score 60.1, dist 4.9m, exact name 'Sandpoint Federal Building', area 440.1m2 (main block; wing/rear partly outside outline). Rejected large neighbour east.
Match confidence: high. Chosen GERS fb0da7af-47bb-4d6a-ae7d-27c4bdaf6341 v2, score 60.1, dist 4.9m, area 440.1m2, evidence ['dist 4.9m', "name-sim 1.00 'Sandpoint Federal Building'"].
Anchor = footprint ring vertex-mean (-116.549178500, 48.276918275), never the NRHP point [-116.54898766299999, 48.277075041000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.8x22.2 m model on footprint axes (u at 89.8°, centre offset 0.6,-2.9 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.3 m / total 9.1 m from nomination form, documented dimensions and photo proportion.
Wall [0.55, 0.28, 0.2, 1], roof [0.62, 0.3, 0.22, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. flat roof with red-tile parapet cap (no red hip), twin pavilions, recessed five-arch lobby/terrace, raised basement, red-brown brick, balconies/diamond tiles. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Twin pavilions wider and projecting clear of the recessed lobby, larger arched windows, deeper iron balconies with rails, legible diamond tiles; arcaded lobby arches full-size between projecting piers; terrace steps widened. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 01000836 Sandpoint Federal Building

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 2/2/2/2/4 = 2.4
Verdict: HELD
Largest discrepancy: Overscaled red hipped slab roof instead of flat roof with red-tile parapet; twin pavilions, recessed arcaded lobby and raised basement missing, beige instead of red-brown brick
footprintProblem: none

Footprint match is confident but massing contradicts Section 7/photo: no pavilion/lobby composition, arched windows render as X shapes, terra-cotta ornament and iron balconies absent.

Final scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Flat roof/red-tile parapet, raised basement, arches and red-brown brick fix stage-3 red hip/beige failures, but twin pavilions/recessed arcaded lobby/balconies/diamond tiles barely legible
footprintProblem: none

Final scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Raised basement, brick and entry stairs retained vs stage-5 with no regression, but twin pavilions/recessed arcaded lobby/balconies/diamond tiles still barely legible on slab mass
footprintProblem: none
