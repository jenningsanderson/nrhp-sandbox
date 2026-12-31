---
nrhp_ref: '83002352'
name: Falls City School House
state: idaho
county: jerome
city: Jerome
address: SE of Jerome
gers_id: 20e548e2-f31b-46f7-a42c-9b6527206963
overture_version: 4
status: finished
held_reason: null
lon: -114.4241061125
lat: 42.6807834
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002352
sculpt: sculpt.py
anchor:
  lon: -114.4241061125
  lat: 42.6807834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005fe921bf239b5cc065daa3dc22574540d05fe811239b5cc07d1c72d822574540d048dfff229b5cc062f0d5332957454063416150269b5cc0c126214729574540ecf65965269b5cc0cb773aa121574540341f2114259b5cc090bbad9921574540a05f4a13259b5cc0300f99f2215745401d28a6c1239b5cc0f5520ceb215745405fe921bf239b5cc065daa3dc22574540
  bbox:
  - -114.4242185
  - 42.6807129
  - -114.4240112
  - 42.6809472
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 83002352 — Falls City School House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story school approx 50x80ft partial basement, shingled gable/hipped roof wide eaves exposed rafters, outset entrance bay low stepped false front segmental arch, stone stoop walls concrete coping, double eight-pane doors twelve-pane transom six-pane sidelights, concrete name panel, bank of six nine-over-nine windows each side entrance and repeated rear, continuous concrete sill, light concrete-block quoins, no end windows, concrete-block rear addition approx 26x18ft gable, high basement windows relieving arches, red brick chimney left ridge. Photo from east: stepped entry bay, window banks, hipped roof.

## Match decision

Point-in-footprint score 90, 405m2 outline converges with documented 15.2x24.4m school plus rear addition. Chosen 20e548e2-f31b-46f7-a42c-9b6527206963 v4 score 90.0, dist 0.0 m,
area 404.6 m2. Anchor = footprint ring vertex-mean (-114.4241061, 42.6807834),
never the NRHP point (-114.42414403899994, 42.68085235800004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.2 m / total 6.8 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: The outset entrance bay lacks its low stepped false front, segmental arch, name panel and light concrete-block quoins, and the six-window banks render short.
footprintProblem: none

Section 7/photo: 50x80 ft school, gable/hipped roof, stepped entry bay, bank of six nine-over-nine windows each side repeated at rear, no end windows, rear concrete-block addition. Model captures hipped massing, entry bay, window banks, blank ends and rear addition in a point-in-footprint 405 m2 outline, but entry identity features are simplified below the pass bar.

Fix round (stage-5): entry bay given low stepped false front, segmental arch with glazed transom, name panel, sidelights and alternating light quoins; window banks rebuilt as six tall sash each side of entry and repeated at rear with continuous sills, basement relieving arches, rear addition fenestrated; panelized.

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Entry doors are solid dark rather than glazed double eight-pane doors, and the stepped false front is subtle.
footprintProblem: none

Stage-5 fixes visible: entry bay has low stepped false front, segmental arch with glazed transom, name panel, sidelights and alternating light quoins; six tall sash each side of the entry repeat at the rear with continuous sills, basement relieving arches, blank stone ends and fenestrated rear addition under the hipped roof. Point-in-footprint outline converges with the documented school; no regression seen.
