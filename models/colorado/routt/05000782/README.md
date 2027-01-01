---
nrhp_ref: 05000782
name: Crawford House
state: colorado
county: routt
city: Steamboat Springs
address: 1184 Crawford Ave.
gers_id: 22eb7696-f936-403a-a3f1-a85031e859c8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.83731645
lat: 40.49083871666667
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000782
sculpt: sculpt.py
anchor:
  lon: -106.83731645
  lat: 40.49083871666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000006CDFED8B95B55AC01FBFB7E9CF3E4440D71F178B95B55AC06C9E7EABD03E4440CBB9145795B55AC0D7DEA7AAD03E444078BBB95395B55AC06445685FD43E4440E39C22D195B55AC0F9043F60D43E4440193DB7D095B55AC05ECAAFD5D43E44402BD9565895B55AC0344B02D4D43E44406C9AD25595B55AC0AAA33E24D73E44401EE0490B97B55AC0FDA19927D73E44405380DE0A97B55AC009089C5BD73E44404C16F71F99B55AC08685A460D73E444041F50F2299B55AC004C765DCD43E44406C0A647696B55AC0F28986D6D43E4440366ACF7696B55AC02284EC61D43E44407756C15E97B55AC04C039A63D43E4440CA541C6297B55AC0BF9CD9AED03E444024415D4997B55AC0BF9CD9AED03E4440EEA0C84997B55AC072BD12EDCF3E44406CDFED8B95B55AC01FBFB7E9CF3E4440
  bbox:
  - -106.8374715
  - 40.49072
  - -106.8372392
  - 40.4909478
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000782 — Crawford House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 south facade viewed: 1892-94 rectangular 32x38ft 2.5-story Romanesque Revival, cut native blond sandstone ashlar both stories, belt courses, hipped standing-seam metal roof, hipped dormers S/W/E + shed dormer N, red brick ridge chimney, c.1920 full-width porch with pediment/columns, arched entry, 1930s 1-story rear addition.

## Match decision

score38.1 dist1.9m margin7.5; footprint 322m2/19.7x25.1m is oversize vs 32x38ft house (113m2) — likely merged house+porch+addition/adjacent; chosen as nearest, flagged oversize.
Chosen GERS `22eb7696-f936-403a-a3f1-a85031e859c8` v1, score 38.1, dist 1.9 m,
area 322 m², margin 7.5, sources OpenStreetMap, Overture height None, name None, evidence ['dist 1.9m'].
Anchor = footprint ring vertex-mean (-106.83731645, 40.49083871666667), never the NRHP point [-106.83721804899994, 40.49075201000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.7×25.1 m block (u at -0.3°, front +v), hip roof, 2 stories.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 10.2 m — 2.5-story stone house/photo; hip ridge above dormers.
Gaps/inference: model rooted in oversize footprint extents, so plan larger than documented house; porch/dormers per photo. Mapillary not used.

## Judge reviews

# Independent judge — 05000782 Crawford House (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2/2.5/2/3.5/2 = 2.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: model plan far larger than documented house; full-width pedimented porch, arched entry, hipped dormers and belt courses token/absent under oversize hip roof
footprintProblem: oversize-merged — 322m2 footprint vs documented 32x38ft house
