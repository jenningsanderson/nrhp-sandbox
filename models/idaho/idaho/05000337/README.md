---
nrhp_ref: '05000337'
name: Foskett, Dr. Wilson, Home and Drugstore
state: idaho
county: idaho
city: White Bird
address: West side of River Rd.
gers_id: ae942eaf-50b5-4952-9b4c-ff6193489849
overture_version: 2
status: finished
held_reason: null
lon: -116.30094604444444
lat: 45.762004822222224
eave_height_m: 4.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000337
sculpt: sculpt.py
anchor:
  lon: -116.30094604444444
  lat: 45.762004822222224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000eb3bbf2841135dc03575c35b8ce1464037fe446543135dc07cd9d1938de14640b9910dff44135dc0f6f301dc87e146409c1fda2244135dc0d3ef0c6487e14640b4da0dec42135dc062c499ba86e146404927b79242135dc0ba6587f887e14640d20d5e0542135dc043ed6de987e14640731fca6141135dc0e9c946318ae14640f614efb641135dc078b240608ae14640eb3bbf2841135dc03575c35b8ce14640
  bbox:
  - -116.3010862
  - 45.7619241
  - -116.300852
  - 45.7621331
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000337 — Foskett, Dr. Wilson, Home and Drugstore

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Joined buildings facing east: south one-story drugstore ~20x40ft, storefront double door centred between two sets of three fixed window panels over diagonal-strip panels, square window over doors boarded, four knee-brace canopy (shake over slats), false front over canopy, corrugated metal over shake pitched roof; north house recessed, 1.5-story 16x14ft main + 12x16ft one-story lean-to north, wrap porch hipped roof turned posts, paired 1/1 sash south of door and in front gable, vent in peak, L-shaped rear addition/woodshed west, brick chimneys at both peaks, weathered wood siding traces of trim paint. Photos west/SW/NW.

## Match decision

nearest 7.6m <=25m assumptive flagged (score 32.4); 246.3m2 outline covers joined house+drugstore, both modelled in outline extents.
Candidate ae942eaf-50b5-4952-9b4c-ff6193489849 v2 score 32.4, dist 7.6m, area 246.3m2, height 4.2141008377075195, evidence ['dist 7.6m']; assumptive flagged (score<34, nearest<=25m).
Anchor = footprint ring vertex-mean (-116.30094604444444, 45.762004822222224), never the NRHP point [-116.30118163899999, 45.76197488200006].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 4.4 m / total 8.8 m from nomination stories/dimensions and photo proportion.
Wall [0.62, 0.54, 0.44, 1], roof [0.52, 0.5, 0.47, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Rear woodshed/addition simplified; canopy shake damage not modelled. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Boarded square window over drugstore doors enlarged; diagonal-strip panels below storefront windows and four knee-brace canopy supports added; turned porch posts, paired 1/1 sash south of house door and in gable with peak vent; brick chimneys at both peaks; rear/north/west documented square windows and woodshed gable opening filled.

footprintProblem: none
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Stage-6 fix (2026-12-31)

Stage-6 fix: canopy knee braces rebuilt as chunky stepped diagonal braces (wall-low to sloped canopy edge, no facade lines/floating posts); weathered walls lightened [0.72,0.63,0.52] with white baseColorFactor over texture (no double-darkening), plain sash accent, chimneys grey-brown.

footprintProblem: none
Status remains HELD (capped ship) pending independent re-judge; JUDGE.md unchanged. `rounds/stage-6.gltf` is byte-identical to the no-argument `candidate.gltf`; rendered 4 azimuths z-buffered with texture x factor and regression-checked vs stage-5.

## Judge reviews

# 05000337 — Foskett, Dr. Wilson, Home and Drugstore — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Drugstore canopy knee braces/diagonal panels and house porch detail are simplified to thin slabs and posts.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Joined east-facing buildings read well: south drugstore with false front, canopy, centre double door between three-panel fixed windows, recessed north 1.5-story house with wrap porch, paired gable windows and lean-to. Square boarded window over drugstore doors is a slit, diagonal-strip panels below storefront windows are absent, canopy shake/knee braces and turned porch posts are minimal, rear L addition/woodshed windows are sparse, and chimneys are small tan blocks. Weathered wood and grey corrugated roofs are right. Closest to the bar in this tranche but still below it.

## Fix instructions (next round)

- Enlarge boarded square window over doors; add diagonal panels and four knee-brace canopy supports.
- Turned porch posts, paired 1/1 sash south of door and in gable with vent; brick chimneys at both peaks.
- Fill rear/north/west documented square windows and woodshed gable opening.

Final scores: 3.5/3.5/3/3/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Canopy knee braces render as thin diagonal lines across the facade and weathered walls are too dark brown.
footprintProblem: none
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Canopy and roofs are flat grey slabs without shake/corrugated texture, and knee braces remain small stepped blocks against the photo braces.
footprintProblem: none
