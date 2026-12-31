---
nrhp_ref: '83002342'
name: Kehrer, Thomas J., House
state: idaho
county: jerome
city: Jerome
address: N of Jerome
gers_id: 66c129ed-064d-4106-9686-214969d56231
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5290723333
lat: 42.8164453333
eave_height_m: 3.1
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002342
sculpt: sculpt.py
anchor:
  lon: -114.5290723333
  lat: 42.8164453333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a2d45e44dba15cc0e12538f5816845402499d53bdca15cc0e12538f5816845402499d53bdca15cc0abb019e082684540293c6876dda15cc0abb019e082684540293c6876dda15cc0a19e3e027f684540a2d45e44dba15cc0a19e3e027f684540a2d45e44dba15cc0e12538f581684540
  bbox:
  - -114.529142
  - 42.816376
  - -114.529008
  - 42.816494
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

# 83002342 — Kehrer, Thomas J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story 31x32ft lava-rock house, basement, shingled gable roof exposed rafters, shingles in gables above one-story stone walls, shed dormer centered rear, centered front door flanked by two double-hung windows, pair windows centered each gable and dormer, concrete lintels/lug sills, centered stoop 6x8ft with pedestal corners, offset left 8x10ft porch pyramidal roof stone walls square posts screen-enclosed. Photo from southwest: stone walls, shingle gables, pyramidal porch left.

## Match decision

Point-in-footprint score 90 but outline 128m2/11x13m exceeds documented 9.4x9.8m house plus porch; documented size inset, remainder demoted to low plinth. Chosen 66c129ed-064d-4106-9686-214969d56231 v4 score 90.0, dist 0.0 m,
area 127.8 m2. Anchor = footprint ring vertex-mean (-114.5290723, 42.8164453),
never the NRHP point (-114.52909518699994, 42.81639134200003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.1 m / total 6.0 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: The paired gable windows float detached in air beyond the roof planes and the rear shed dormer carries one window, not the documented pair.
footprintProblem: too-big

Section 7/photo: 31x32 ft 1.5-story lava-rock house, shingle gables, centred front door flanked by windows, offset pyramidal-roof porch. Model has stone walls, porch and stoop, but roof/gable treatment is malformed, shingle gables are not distinct from roof, and the 128 m2 outline exceeds the documented house-plus-porch, with inset placement on a plinth unverified.

Fix round (stage-5): paired gable windows seated in both shingle gable ends (not floating on the south slope), rear shed dormer widened with documented pair at eave line, dark shingle roof/gables distinct from lava rock, porch screen panels, stoop/porch compressed, dark demoted plinth; panelized <=1.25m, pale-framed proud openings.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The 128 m2 outline and dark plinth still exceed the documented 31x32 ft house plus porch, capping footprint fit.
footprintProblem: too-big

Re-judge of current candidate.gltf (z-buffered texture-aware front/ends/plan/iso): stage-5 fixes visible — paired windows seated in both dark shingle gable ends, rear shed dormer widened with paired windows at the eave line, screened offset pyramidal porch, centred door flanked by sash and stoop. No floating gable windows or other regression seen; stone texture and dark roof/gables read, but the too-big footprint cap remains.
