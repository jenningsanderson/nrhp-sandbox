---
nrhp_ref: '83002345'
name: Huer Well House/Water Tank
state: idaho
county: jerome
city: Jerome
address: NE of Jerome
gers_id: ca69d2ee-1e66-42b2-83b4-07aeb7444a68
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4444992
lat: 42.7669953
eave_height_m: 3.05
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002345
sculpt: sculpt.py
anchor:
  lon: -114.4444992
  lat: 42.7669953
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aebf80b9719c5cc04f4b62ff2b62454025389ac8719c5cc0bf1479ed2d624540e3cc0aa0739c5cc03c646fce2d6245406c54f190739c5cc0cc9a58e02b624540aebf80b9719c5cc04f4b62ff2b624540
  bbox:
  - -114.4445572
  - 42.766964
  - -114.4444412
  - 42.7670266
publishable: false
footprint_problem: too-small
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

# 83002345 — Huer Well House/Water Tank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story well house approx 26x34ft, dark green hexagonal composition shingles on gambrel roof with eave kick, centered interior brick chimney, green shiplap gables above approx 10ft rubble walls, centered shed dormer front and rear continuous with upper gambrel angle, pair double-hung windows each dormer and gable, wide front opening filled shiplap with single door, rear door, window offset right each side wall, six-over-one sash, concrete lintels, attached approx 8x13ft flat concrete-top water tank projecting left with rear wall extension. Photo from northeast: true gambrel, dormer, low tank left.

## Match decision

Chosen 60m2/9.2x6.5m at 7.8m under-measures documented 7.9x10.4m house plus tank, so too-small; documented size modelled centred on footprint. Chosen ca69d2ee-1e66-42b2-83b4-07aeb7444a68 v4 score 32.2, dist 7.8 m,
area 59.9 m2. Anchor = footprint ring vertex-mean (-114.4444992, 42.7669953),
never the NRHP point (-114.44465058399999, 42.76703677300003).
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.05 m / total 6.4 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.2, 0.32, 0.26, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: The gambrel roof renders as one steep open-ended slope with exposed white gable interiors, not the documented dark-green gambrel with eave kick and green shiplap gables.
footprintProblem: too-small

Section 7/photo: 26x34 ft well house, gambrel, centred shed dormers front/rear with paired windows, attached 8x13 ft flat-top tank. Model keeps green roof colour, tank block, door and side windows, but dormers are undersized singles and the 60 m2 outline under-measures the documented house plus tank.

Fix round (stage-5): true closed two-slope gambrel with eave kick and green shiplap gables (panelized profile strips, no open slope/interior), centred shed dormers enlarged to eave line with paired windows front/rear, paired gable windows, shiplap-filled front opening; panelized.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The 60 m2 outline still under-measures the documented 26x34 ft well house plus tank, and dormer windows sit nearly flush in the gambrel slope.
footprintProblem: too-small

Stage-5 fix visible: gambrel is now a true closed two-slope form with green shiplap gables and eave kick, paired gable windows, and centred shed dormers with paired windows front and rear; tank block, door and side window remain. No open slope or exposed interior regression; the too-small footprint cap remains.
