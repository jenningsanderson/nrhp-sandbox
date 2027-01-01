---
nrhp_ref: 88001016
name: Lathrop, J. V., House
state: colorado
county: montrose
city: Montrose
address: 718 Main St.
gers_id: abd7df51-96b3-482f-a313-bef950ed6260
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87253708333333
lat: 38.48192343333333
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001016
sculpt: sculpt.py
anchor:
  lon: -107.87253708333333
  lat: 38.48192343333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008CBB41B4D6F75AC00B7BDAE1AF3D4340F17D16F0D7F75AC07BA01518B23D4340DEF5E340D9F75AC0E185634CB03D4340E52E1DCED7F75AC06CD102B4AD3D43408C1766FCD6F75AC0AD0210D2AE3D434056BCEC32D7F75AC0B2913534AF3D43408CBB41B4D6F75AC00B7BDAE1AF3D4340
  bbox:
  - -107.8726351
  - 38.4818635
  - -107.8724795
  - 38.4819975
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

# 88001016 — Lathrop, J. V., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1902 Free Classic Queen Anne 2.5-story wood clapboard stone foundation asymmetrical multi-gable, large steep front gable geometric stickwork squares cross gables, wraparound porch classical columns spindle balustrade conical porch tower, Palladian window pedimented porch.

## Match decision

score37 dist3m margin1 over named duplicate 232m2 at 23m; nearest chosen flagged duplicate ambiguity.
Chosen GERS `abd7df51-96b3-482f-a313-bef950ed6260` v2, score 36.6, dist 3.4 m,
area 102 m², margin 0.1, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.73501443862915, name None, evidence ['dist 3.4m'].
Anchor = footprint ring vertex-mean (-107.87253708333333, 38.48192343333333), never the NRHP point [-107.87244514899999, 38.481915850000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.7×9.3 m block (u at -48.7°, front +v), gable_v roof, 2 stories.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.6 m / total 10.8 m — Overture 4.74m below eave; form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 88001016 Lathrop, J. V., House (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: wraparound porch with conical tower displaced to side strip; stickwork gable, Palladian window and spindle balustrade absent
footprintProblem: none
