---
nrhp_ref: 09001281
name: Cox Barn
state: idaho
county: latah
city: Kendrick
address: 1290 American Ridge Rd.
gers_id: 7f6c862f-98bf-4844-8ad6-39150f33de61
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.71433409999999
lat: 46.60627783333334
eave_height_m: 4.3
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001281
sculpt: sculpt.py
anchor:
  lon: -116.71433409999999
  lat: 46.60627783333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000dd87a2bb72d5dc09d4429c69e4d4740410ddfc2ba2d5dc0df1f4a0f9e4d4740d7732db5b92d5dc0a29cc310944d474085cc9541b52d5dc09cab41f3944d47404a247612b62d5dc003ce52b29c4d47406796a9eeb62d5dc0c8e3b3869c4d47400dd87a2bb72d5dc09d4429c69e4d4740
  bbox:
  - -116.714524
  - 46.6060811
  - -116.714188
  - 46.6064079
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001281 — Cox Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

c.1920 dairy barn 38x93ft facing north, gambrel standing-seam metal roof, two louvered gabled cupolas, lower third rusticated concrete block, upper horizontal weatherboard (white in photos), shallow shed wrap west/south/east, north double door + six-pane transom, flanking six-pane windows, loading door, hayloft double door in gable under hay hook flanked by four-over-four windows, east milk-room extension with gabled roof, rows of six-pane hopper windows on long sides, south wide door + eight-pane gable window. Photos 1-7.

## Match decision

NRHP point is ~200m N of farmstead cluster. Chosen 684m2 merged barn+shed-wrap outline (34x21m) over nearer fragments; documented 11.6x28.3m barn inset dominant, shed wraps/milk room shrunk. Rejected 184/253m2 fragments as outbuildings/partial roofs. Chosen 7f6c862f-98bf-4844-8ad6-39150f33de61 v4, score 0.0, dist 199.5 m,
area 684.2 m2. Anchor = footprint ring vertex-mean (-116.71433409999999, 46.60627783333334),
never the NRHP point (-116.71527971899997, 46.60811311100008).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 90 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 4.3 m / total 9.6 m from nomination form, documented
dimensions and photo proportion. Wall [0.9, 0.88, 0.84, 1], roof [0.62, 0.64, 0.66, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: 684m2 merged barn+shed outline vs documented 38x93ft/328m2 barn inset within it; lower rusticated-block third not distinguished from weatherboard
footprintProblem: too-big
