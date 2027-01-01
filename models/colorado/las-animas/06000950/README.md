---
nrhp_ref: 06000950
name: Zion's German Lutheran Church
state: colorado
county: las-animas
city: Trinidad
address: 510 Pine St.
gers_id: 7c9915a7-b46d-4d0d-b37b-d47d2d2fff11
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.514145125
lat: 37.17341985
eave_height_m: 5.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000950
sculpt: sculpt.py
anchor:
  lon: -104.514145125
  lat: 37.17341985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000D2D73DC3E5205AC0B020CD58349642402F1686C8E9205AC0C22F9A3A34964240351B75BEE9205AC07C197BE530964240A23C98B9E5205AC06A0AAE0331964240D2D73DC3E5205AC0B020CD5834964240
  bbox:
  - -104.514269
  - 37.1733672
  - -104.5140213
  - 37.1734725
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000950 — Zion's German Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1890 Late Victorian brick church sandstone foundation wood shingle steep gable, front tower with spire/pinnacles half-timber gable rose window, arched side windows, faces north Pine St.

## Match decision

score38 dist2m margin7 over 148m2; chosen 246m2.
Chosen GERS `7c9915a7-b46d-4d0d-b37b-d47d2d2fff11` v4, score 38.5, dist 1.5 m,
area 246 m², margin 7.4, sources Microsoft ML Buildings, Overture height 5.185233116149902, name None, evidence ['dist 1.5m'].
Anchor = footprint ring vertex-mean (-104.514145125, 37.17341985), never the NRHP point [-104.51428399499997, 37.17339589900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.8×11.2 m block (u at 1.0°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 5.2 m / total 9.4 m — Overture 5.19m ~eave; spire above total.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 06000950 Zion's German Lutheran Church (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2/3.5/4 = 3.00
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: front tower with spire/pinnacles absent — roof pyramid token is not a spire; half-timber gable and rose window missing, arched side windows oversized
footprintProblem: none
