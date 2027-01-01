---
nrhp_ref: 1048752
name: Benevolent and Protective Order of Elks Lodge
state: colorado
county: montrose
city: Montrose
address: 107 S. Cascade Ave.
gers_id: 6f068eaf-fcf1-42c5-8391-fc50c7ebeb96
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87529215
lat: 38.4786614
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000260
sculpt: sculpt.py
anchor:
  lon: -107.87529215
  lat: 38.4786614
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006842EE7D05F85AC06FD39FFD483D434085F6A05607F85AC0E80F7283463D43409F16CD1404F85AC01B081390403D434082621A3C02F85AC0A2CB400A433D43406842EE7D05F85AC06FD39FFD483D4340
  bbox:
  - -107.8754479
  - 38.4785328
  - -107.8751364
  - 38.47879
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

# 04000260 — Benevolent and Protective Order of Elks Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 distant viewed: brick Elks lodge two floors+basement stone trim asphalt roof, projecting stairwell, one-story service area SE corner, eight double-hung south windows red brick lintels/sills, parapet mission gable detail in photo.

## Match decision

score90 point-in margin74; 344m2.
Chosen GERS `6f068eaf-fcf1-42c5-8391-fc50c7ebeb96` v2, score 90.0, dist 0.0 m,
area 344 m², margin 73.6, sources OpenStreetMap, Microsoft ML Buildings, Overture height 6.79047966003418, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-107.87529215, 38.4786614), never the NRHP point [-107.87529717099994, 38.47869245600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.6×12.9 m block (u at -49.2°, front +v), flat roof, 2 stories.
2. Openings/features: 5 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.4 m / total 8.6 m — Overture 6.79m ~eave; parapet total.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 04000260 Benevolent and Protective Order of Elks Lodge (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: mission-gable parapet detail and projecting stairwell absent; one-story service area token, eight south windows sparse
footprintProblem: none
