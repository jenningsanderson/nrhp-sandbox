---
nrhp_ref: 99001144
name: Hayden Rooming House
state: colorado
county: routt
city: Hayden
address: 295 S. Poplar St.
gers_id: e1ad908d-d40c-491d-951b-f3224fd1ca89
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.25921847500001
lat: 40.49212695
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001144
sculpt: sculpt.py
anchor:
  lon: -107.25921847500001
  lat: 40.49212695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000CCEE0EF97D05AC036A33039FF3E4440894BE9F497D05AC08B9356D7FC3E44407ED4152296D05AC0BA17F3CEFC3E4440CBB6781D96D05AC06627CD30FF3E44400CCEE0EF97D05AC036A33039FF3E4440
  bbox:
  - -107.2592747
  - 40.4920901
  - -107.2591623
  - 40.4921638
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001144 — Hayden Rooming House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1910 2.5-story ornamental concrete block rooming house, rock-faced block walls plain block foundation, central hipped roof four intersecting gables decorative wood-shingle gable ends, standing-seam metal roof, small widow walk at peak, full-width front porch, white wood windows, faces east Poplar St.

## Match decision

score37.5 dist2.5m margin9.6; 76m2/9.4x8.0m house footprint.
Chosen GERS `e1ad908d-d40c-491d-951b-f3224fd1ca89` v4, score 37.5, dist 2.5 m,
area 76 m², margin 9.6, sources Microsoft ML Buildings, Overture height 2.804105758666992, name None, evidence ['dist 2.5m'].
Anchor = footprint ring vertex-mean (-107.25921847500001, 40.49212695), never the NRHP point [-107.25927325699996, 40.492186280000055].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.4×8.0 m block (u at -0.7°, front +v), hip roof, 2 stories.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.6 m / total 9.8 m — Overture 2.80m is one-story, rejected; 2.5-story form/photo eave 6.6 total 9.8.
Gaps/inference: intersecting gables simplified to hip + front dormer/gable; widow walk as small box. Mapillary not used.

## Judge reviews

# Independent judge — 99001144 Hayden Rooming House (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: four intersecting gables, widow walk and full-width front porch simplified to hip + token dormer/side porch; ornamental concrete-block texture only palette-deep
footprintProblem: none
