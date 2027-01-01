---
nrhp_ref: 02000538
name: Routt County National Bank Building
state: colorado
county: routt
city: Steamboat Springs
address: 802-806 Lincoln Ave.
gers_id: eab4843f-3c8f-4e9c-ade8-b821a663311a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.83458305
lat: 40.486494125
eave_height_m: 7.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000538
sculpt: sculpt.py
anchor:
  lon: -106.83458305
  lat: 40.486494125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000D12A8E5E68B55AC038E27FE14B3E44405D8B16A06DB55AC026DEA6E4413E4440119B7E3F6BB55AC0C80FF0FF3E3E4440843AF6FD65B55AC04654F2FB483E4440D12A8E5E68B55AC038E27FE14B3E4440
  bbox:
  - -106.834816
  - 40.4862976
  - -106.8343501
  - 40.4866907
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000538 — Routt County National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1919 two-story flat-roof pressed red/blond brick + blond sandstone, 50x140ft with 1-story rear addition, six first-story bays double storefront, semicircular-arch display windows fanlight transoms, two arched entries, second story nine 1-over-1 windows in three sets of three, sandstone belt courses.

## Match decision

score90 point-in-footprint margin65.6; 43.4x15.7m matches 140x50ft; adjacent First National footprint rejected (separate ref).
Chosen GERS `eab4843f-3c8f-4e9c-ade8-b821a663311a` v1, score 90.0, dist 0.0 m,
area 683 m², margin 65.6, sources OpenStreetMap, Overture height None, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.83458305, 40.486494125), never the NRHP point [-106.83458574299999, 40.486379803000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.4×15.7 m block (u at 51.1°, front +v), flat roof, 2 stories.
2. Openings/features: 6 front/back bays, 8 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.6 m / total 8.1 m — two-story commercial/photo proportion.
Gaps/inference: rear addition not separately massed; nine upper windows simplified to six-bay rhythm. Mapillary not used.

## Judge reviews

# Independent judge — 02000538 Routt County National Bank Building (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: six-bay arched storefront arcade, fanlight transoms, twin arched entries and nine upper windows in 3x3 sets absent; long flat-roof slab with tiny regular windows
footprintProblem: oversize-merged — 1-story rear addition modelled at full 2-story height
