---
nrhp_ref: 95001148
name: Maxwell Building
state: colorado
county: routt
city: Steamboat Springs
address: 840 Lincoln Ave.
gers_id: 81fbcbc3-a7d6-4884-8da3-5145cf680c09
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.83486777499999
lat: 40.486609125
eave_height_m: 7.5
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001148
sculpt: sculpt.py
anchor:
  lon: -106.83486777499999
  lat: 40.486609125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000AAB5300B6DB55AC008B4CFBE4D3E4440FCD2911271B55AC07D451218463E44406DA818E76FB55AC095BB2AAB443E4440E7EA22E06BB55AC0B5E9BE524C3E4440AAB5300B6DB55AC008B4CFBE4D3E4440
  bbox:
  - -106.8350264
  - 40.4864706
  - -106.8347092
  - 40.4867476
publishable: false
footprint_problem: none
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

# 95001148 — Maxwell Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1908 two-story corner storefront, sandstone foundation running-bond brick, south facade 50ft recessed storefront door display windows, central half-light stair door, rock-faced sandstone string courses, five evenly spaced 1-over-1 second-story windows, parapet centered peak + end peaks stone coping, diamond brickwork, brick pilasters.

## Match decision

score90 point-in-footprint margin53.9; footprint 257m2/33.2x7.7m long rectangle (depth along 9th St), adjacent 593/514m2 row footprints rejected.
Chosen GERS `81fbcbc3-a7d6-4884-8da3-5145cf680c09` v1, score 90.0, dist 0.0 m,
area 257 m², margin 53.9, sources OpenStreetMap, Overture height None, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.83486777499999, 40.486609125), never the NRHP point [-106.83482896499999, 40.486646188000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.2×7.7 m block (u at 51.1°, front +v), flat roof, 2 stories.
2. Openings/features: 5 front/back bays, 8 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.5 m / total 8.6 m — two-story + peaked parapet/photo.
Gaps/inference: centered parapet peak as box; diamond brickwork not modelled; long side treated as front. Mapillary not used.

## Judge reviews

# Independent judge — 95001148 Maxwell Building (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: 50ft south facade with five upper windows, recessed storefront and peaked parapet not legible; long side treated as front with tiny sparse windows and token parapet peak
footprintProblem: none — long rectangle, orientation questionable
