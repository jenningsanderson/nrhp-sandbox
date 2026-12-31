---
nrhp_ref: '87001600'
name: Jerome County Courthouse
state: idaho
county: jerome
city: Jerome
address: N. Lincoln
gers_id: fc6c1ece-dde1-4a63-af62-c54033e84c32
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.51802295
lat: 42.72645785
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001600
sculpt: sculpt.py
anchor:
  lon: -114.51802295
  lat: 42.72645785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e70eacf424a15cc0b75b374a035d4540c79e3d9729a15cc0c9981650035d4540035bca9e29a15cc070500cdaf55c454023cb38fc24a15cc05f132dd4f55c4540e70eacf424a15cc0b75b374a035d4540
  bbox:
  - -114.5181653
  - 42.7262521
  - -114.5178806
  - 42.7266636
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001600 — Jerome County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story courthouse on raised basement, original rectangular plan modified by compatible 1975 stucco/brick addition south wall, front elevation five bays centered entrance, reinforced concrete veneered red brick common bond, tooled granite foundation, flat roof, multi-light steel sash, cream terra cotta foliate fluted entrance pillars, attic frieze, sills/lintels, planters flanking front steps, Art Deco setback entrance. Photo from northwest: long brick facade, terra-cotta trim, lighter south addition.

## Match decision

Named point-in outline 1050m2/23.1x45.4m merges historic courthouse with 1975 south addition; historic block modelled in north portion, addition demoted lower, so merged. Chosen fc6c1ece-dde1-4a63-af62-c54033e84c32 v2 score 115.0, dist 0.0 m,
area 1050.5 m2. Anchor = footprint ring vertex-mean (-114.5180230, 42.7264579),
never the NRHP point (-114.51788527499997, 42.726596190000066).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 10.2 m / total 11.0 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.52, 0.3, 0.24, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: The 1975 south addition renders as a huge blank cream block and the cream terra-cotta Art Deco entrance/frieze is reduced to a minimal doorway, so the five-bay front does not read.
footprintProblem: too-big

Section 7/photo: two-story red-brick courthouse on raised basement, flat roof, five-bay front with centred setback entrance, terra-cotta pillars/frieze/sills, compatible 1975 addition. Model has flat-roofed brick block, regular dark sash and lower addition, but the 1050 m2 outline merges historic block with addition and inset placement is approximate, capping footprint fit.

Fix round (stage-5): 1975 addition inset/set back, lowered, brick-clad and fenestrated both floors (no blank cream block) with southern merged-outline remainder demoted to dark plinth; five-bay front articulated with pilasters, stepped terra-cotta entrance portal/fluted pillars/frieze panels/planters; panelized.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The merged 1050 m2 outline still combines the historic courthouse with the 1975 addition, so extent/placement remain overstated.
footprintProblem: too-big

Stage-5 fixes visible: 1975 addition is inset/set back, lowered, brick-clad and fenestrated on both floors with the southern remainder demoted to a dark plinth; five-bay front reads with pilasters, stepped terra-cotta entrance portal, fluted pillars, frieze panels and planters over the raised basement. No blank cream block regression; the too-big footprint cap remains.
