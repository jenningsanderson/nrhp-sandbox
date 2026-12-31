---
nrhp_ref: '11000523'
name: Bohman, Axel, House
state: idaho
county: latah
city: Troy
address: 116 N. Main St.
gers_id: da1600bb-dae6-4981-bb42-6615542373a5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.77257224
lat: 46.740853449999996
eave_height_m: 3.7
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000523
  shpo_form: https://history.idaho.gov/wp-content/uploads/2018/09/Bohman_Axel_House_11000523.pdf
sculpt: sculpt.py
anchor:
  lon: -116.77257224
  lat: 46.740853449999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ea6404af71315dc0d4282499d55e4740a85bd14172315dc05116bebed65e4740a0d4a8d175315dc0e180f167d35e47404d21a17774315dc0a75a0bb3d05e474067f915c671315dc0e757ce39d35e47406125d52d71315dc047f07508d25e4740e523ce2f6f315dc0404173e7d35e47408b4bfa2070315dc02250a2cad55e47405b689da770315dc0574ff74bd55e47404fd1ec1571315dc03f219628d65e4740ea6404af71315dc0d4282499d55e4740
  bbox:
  - -116.7728161
  - 46.740744
  - -116.7724113
  - 46.7409285
publishable: false
footprint_problem: one-of-several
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

# 11000523 — Bohman, Axel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1914 Bungalow/Craftsman, off-center entrance with gabled hood on two wood columns, cottage window with leaded header north of door, three-part leaded window south, SE sunroom with three long eight-pane windows per side, standing-seam roof broad eaves ornamental rafters/braces, substantial front-gabled dormer with ribbon of four six-pane casements, NW side paired/single one-over-one sash, rear shed dormer with three sash + small open porch. Photos 1-3 (SHPO form; NPS photos not digitized).

## Match decision

Axel (116) and Ole (114) Bohman houses share one merged 307m2 GERS footprint (duplicate GERS grouped); Axel modelled in NW half by address order along Main St, Ole in SE half in its own script. NRHP points ~30m SE of footprint. Chosen da1600bb-dae6-4981-bb42-6615542373a5 v4, score 9.6, dist 30.4 m,
area 307.0 m2. Anchor = footprint ring vertex-mean (-116.77257224, 46.740853449999996),
never the NRHP point (-116.77237716399998, 46.740531657000076).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 3.7 m / total 7.3 m from nomination form, documented
dimensions and photo proportion. Wall [0.82, 0.78, 0.7, 1], roof [0.55, 0.3, 0.24, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Shares merged 307m2 footprint with Ole Bohman House, modelled in NW half by address order only; walls beige not pink with teal/cream trim
footprintProblem: one-of-several
