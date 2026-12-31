---
nrhp_ref: '78001073'
name: First Methodist Church
state: idaho
county: latah
city: Moscow
address: 322 E. 3rd St.
gers_id: 66aa6188-a8a5-4217-97bc-7c2c1d066fa5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.99768607499999
lat: 46.732595725
eave_height_m: 9.0
total_height_m: 25.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001073
sculpt: sculpt.py
anchor:
  lon: -116.99768607499999
  lat: 46.732595725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075b05989d43f5dc0e7aa798ec85d4740cf0138acdf3f5dc0f9b94670c85d4740c9e53fa4df3f5dc0cc05d3d5c25d4740a534f680d43f5dc04fb6dcf4c25d474075b05989d43f5dc0e7aa798ec85d4740
  bbox:
  - -116.9980269
  - 46.7325084
  - -116.9973452
  - 46.732683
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

# 78001073 — First Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1904 basalt stone church, contrasting towers: large SE corner clock/belfry tower dominant, shorter NE tower, abbreviated SW tower steep hipped roof, Romanesque massing Gothic stained glass, rough black basalt, truncated hipped roof protruding gables mock dome, granite Gothic arches/trim/buttress caps, round gable windows. Additions 1923 Sunday school north, 1959-60 education rear. Photo front from SE: spired clock tower, louvered belfry.

## Match decision

Point-in-footprint named First United Methodist Church score112, but 980m2 rectangle merged with additions; historic church modelled dominant at east end, additions demoted west low. Chosen 66aa6188-a8a5-4217-97bc-7c2c1d066fa5 v2, score 111.6, dist 0.0 m,
area 980.1 m2. Anchor = footprint ring vertex-mean (-116.99768607499999, 46.732595725),
never the NRHP point (-116.99759548399999, 46.732521604000056).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 9.0 m / total 25.5 m from nomination form, documented
dimensions and photo proportion. Wall [0.2, 0.19, 0.2, 1], roof [0.34, 0.33, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 980m2 rectangle merged with 1923/1959 additions modelled as long low block; basalt near-black with granite Gothic trim/buttress caps absent, clock/belfry detail weak
footprintProblem: too-big
