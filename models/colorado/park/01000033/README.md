---
nrhp_ref: 262171
name: Colorado Salt Works
state: colorado
county: park
city: Hartsel
address: 3858 US 285
gers_id: 72b18cd6-4dc5-40d2-8516-3649115bacc8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.94622875
lat: 38.953272325
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000033
sculpt: sculpt.py
anchor:
  lon: -105.94622875
  lat: 38.953272325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000984231C3907C5AC0CD012780077A43405870E4268F7C5AC0D0BDE204017A4340E1A1DE428D7C5AC0F9AC2127027A434022742BDF8E7C5AC08AB03CA3087A4340984231C3907C5AC0CD012780077A4340
  bbox:
  - -105.9463356
  - 38.9531561
  - -105.9461219
  - 38.9533886
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000033 — Colorado Salt Works

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 barn viewed: L-shaped two-story kettle house monitor roof ventilation, vertical board siding square nails, large openings fuel/salt, upper glazing, mortise-tenon; rectangular barn 500ft west not modelled (photo 1 is barn).

## Match decision

score52 dist18m margin52; 252m2/23.5x10.7m kettle house leg.
Chosen GERS `72b18cd6-4dc5-40d2-8516-3649115bacc8` v4, score 52.0, dist 18.0 m,
area 252 m², margin 52.0, sources Microsoft ML Buildings, Overture height None, name None, evidence ['dist 18.0m', 'polygon-overlap 1.00'].
Anchor = footprint ring vertex-mean (-105.94622875, 38.953272325), never the NRHP point [-105.94592246036511, 38.95314465787964].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.5×10.7 m block (u at -68.7°, front +v), gable_u roof, 2 stories.
2. Openings/features: 5 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.4 m / total 9.4 m — two-story monitor form; monitor above total.
Gaps/inference: L/monitor simplified rectangle+monitor box; photo viewed was barn, kettle from text. Mapillary not used.

## Judge reviews

# Independent judge — 01000033 Colorado Salt Works (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos (photo 1 is barn; kettle house from text)); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/2.5/2.5/3.5/3.5 = 3.00
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: L-shaped kettle house simplified to rectangle, monitor roof token; large fuel/salt openings and upper glazing replaced by small regular windows vs text
footprintProblem: none
