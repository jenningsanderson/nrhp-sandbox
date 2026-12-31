---
nrhp_ref: '83002346'
name: Havens, Bert and Fay, House
state: idaho
county: jerome
city: Hazelton
address: N of Hazelton
gers_id: 64ca27e7-e52e-49b9-8a1e-128028d47cfc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.13368625
lat: 42.6050715
eave_height_m: 3.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002346
sculpt: sculpt.py
anchor:
  lon: -114.13368625
  lat: 42.6050715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003ba8c4758c885cc0734bab21714d45402366f6798c885cc00cea5be6744d45401b0de02d90885cc06bf294d5744d45404b917c2590885cc0d253e410714d45403ba8c4758c885cc0734bab21714d4540
  bbox:
  - -114.1338
  - 42.605013
  - -114.133573
  - 42.60513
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

# 83002346 — Havens, Bert and Fay, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story house approx 29ft wide 50ft long, shallow shingled gable roof, approx 8ft outset porch low shed roof across right three-quarters of gable facade wrapping right wall, exterior fireplace back left of front entrance chimney through left gable overhang, approx 12ft sunroom outset 8ft past midpoint left wall with 8ft bay, lower cross gables over sunroom and right roof, interior stone chimney at roof intersection, stucco gables above stone walls, front door right of center sidelights, four porch piers low porch wall rounded concrete top, three-over-one sash, nine-pane casement panels sunroom and left corner. Photo from northeast: gable facade, wrap porch, cross gable.

## Match decision

Chosen 235m2/18.5x12.8m at 5.0m exceeds documented 15.2x8.8m house plus porch/sunroom; documented massing inset, remainder demoted to low plinth. Chosen 64ca27e7-e52e-49b9-8a1e-128028d47cfc v4 score 35.0, dist 5.0 m,
area 234.9 m2. Anchor = footprint ring vertex-mean (-114.1336862, 42.6050715),
never the NRHP point (-114.13362423899997, 42.60496954400003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.0 m / total 5.4 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: The 8 ft outset porch across the right three-quarters of the facade wrapping the right wall is truncated to a small end porch, and no front door with sidelights reads.
footprintProblem: too-big

Section 7/photo: 29x50 ft one-story house, shallow gable, wrap porch, sunroom outset with cross gables, exterior and interior chimneys, stucco gables. Model has long gable massing, sunroom/cross-gable hint, both chimneys and cream gable triangles, but the 235 m2 outline exceeds the documented house plus porch/sunroom and inset placement is unverified.

Fix round (stage-5): 8ft outset porch rebuilt across right three-quarters of east gable facade wrapping the south wall (L-plan, low stone walls, piers/columns, beams, shed roofs, entrance gaps/steps), front door with sidelights, sunroom panels split; panelized, dark demoted plinth.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The 235 m2 outline/plinth still exceeds the documented 29x50 ft house plus porch and sunroom, capping footprint fit.
footprintProblem: too-big

Stage-5 fix visible: 8 ft outset porch rebuilt across the right three-quarters of the east gable facade and wrapping the south wall with low stone walls, piers/columns, beams, shed roofs and steps; front door with sidelights reads, sunroom cross-gable and both chimneys remain. No regression seen; the too-big cap remains.
