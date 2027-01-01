---
nrhp_ref: 79000618
name: Park County Courthouse and Jail
state: colorado
county: park
city: Fairplay
address: 418 Main St.
gers_id: 96713429-9184-4ec2-adaf-bc28337f57ab
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.00222441666666
lat: 39.22532773333334
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000618
sculpt: sculpt.py
anchor:
  lon: -106.00222441666666
  lat: 39.22532773333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000D00000029A5B10724805AC0A83BAAF5D99C43401D0E017624805AC02CAA3418D99C43400BA0731225805AC03DCD6ED2D99C4340999CDA1926805AC062951CC1D79C4340EDB4DA6825805AC074BE8EEED69C4340B7706AB125805AC04B87985CD69C4340116047D224805AC0FE4BAD52D59C4340A6ACF07824805AC069723106D69C43401751C9EF23805AC00A849D62D59C4340896B6BFA22805AC0E58DDD4FD79C4340BE95366623805AC0D90D36D0D79C43406B0DA5F622805AC014DE2FB0D89C434029A5B10724805AC0A83BAAF5D99C4340
  bbox:
  - -106.0023255
  - 39.2252601
  - -106.002134
  - 39.2254016
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000618 — Park County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed (jail foreground, courthouse right): 1874 square two-story full basement red stone courthouse south six bays east/west two north four, gabled south roof lower hips sides boxed cornice consoles; stone jail separate not modelled.

## Match decision

score83 dist6m name Old Park County Courthouse margin33; 162m2.
Chosen GERS `96713429-9184-4ec2-adaf-bc28337f57ab` v3, score 82.9, dist 6.4 m,
area 162 m², margin 32.5, sources OpenStreetMap, Overture height None, name 'Old Park County Courthouse', evidence ['dist 6.4m', 'polygon-overlap 1.00', "name-sim 0.77 'Old Park County Courthouse'"].
Anchor = footprint ring vertex-mean (-106.00222441666666, 39.22532773333334), never the NRHP point [-106.00221381638748, 39.22545774239].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.0×13.9 m block (u at 52.2°, front +v), gable_v roof, 2 stories.
2. Openings/features: 6 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.0 m / total 10.0 m — two-story stone form/photo.
Gaps/inference: jail not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 79000618 Park County Courthouse and Jail (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3.5/2.5/3.5/4.5 = 3.50
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: square two-story stone courthouse massing/bays match, but boxed cornice with consoles, full basement and gable/hip roof differentiation weak
footprintProblem: none — jail separate, not modelled
