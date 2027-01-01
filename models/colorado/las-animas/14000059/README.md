---
nrhp_ref: 14000059
name: Emerick, Charles, House
state: colorado
county: las-animas
city: Trinidad
address: 1211 Nevada Ave.
gers_id: ab4bd633-e34b-414c-a78c-279d1e033117
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.510512625
lat: 37.179489399999994
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000059
sculpt: sculpt.py
anchor:
  lon: -104.510512625
  lat: 37.179489399999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000F0315871AA205AC0ECAD3720F89642408B0D277AAA205AC0383F0FFFFA9642402467BC08AE205AC09D4C37E4FA96424054EB5800AE205AC051BB5F05F8964240F0315871AA205AC0ECAD3720F8964240
  bbox:
  - -104.5106222
  - 37.179444
  - -104.510403
  - 37.1795348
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

# 14000059 — Emerick, Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF not digitized (text-only): 1905 one-story asymmetrical rough-faced sandstone 48x32ft, prominent SE tower front-gabled projection hipped roof flared eaves brackets, three hipped dormers, composite shingles, red brick chimney, sandstone sills.

## Match decision

score36 dist4m margin2 over 168m2 duplicate; chosen 187m2.
Chosen GERS `ab4bd633-e34b-414c-a78c-279d1e033117` v4, score 36.2, dist 3.8 m,
area 187 m², margin 1.8, sources Microsoft ML Buildings, Overture height 3.9550604820251465, name None, evidence ['dist 3.8m'].
Anchor = footprint ring vertex-mean (-104.510512625, 37.179489399999994), never the NRHP point [-104.51036764399998, 37.179551410000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.3×9.7 m block (u at 1.1°, front +v), hip roof, 1 story.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 7.0 m — Overture 3.96m ~eave; ridge/tower form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 14000059 Emerick, Charles, House (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: prominent SE tower/front-gabled projection reduced to end pyramid token; three hipped dormers token, asymmetrical plan stretched long vs text
footprintProblem: none
