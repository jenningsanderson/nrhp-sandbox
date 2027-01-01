---
nrhp_ref: 07001395
name: Fairplay Hotel
state: colorado
county: park
city: Fairplay
address: 500 Main St.
gers_id: 367e3556-bbc4-447c-a0da-0c0b16400fde
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.00142199999999
lat: 39.22468275
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001395.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001395.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001395
sculpt: sculpt.py
anchor:
  lon: -106.00142199999999
  lat: 39.22468275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000A26B15B314805AC0ECA0B71DBF9C4340B2857BC017805AC0D2808B5FC29C43402475A7E015805AC07DE65196C69C4340B2E19F0818805AC034000AE4C89C43403FBE29511B805AC056EF1582C19C4340A137CB1B16805AC04CB560F3BB9C4340A26B15B314805AC0ECA0B71DBF9C4340
  bbox:
  - -106.0016673
  - 39.2244858
  - -106.0012634
  - 39.2248807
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

# 07001395 — Fairplay Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1922 two-story Rustic L hotel wood shingle walls board water table concrete/river-rock foundation piers porch chimneys, broad clipped gable asphalt false-thatch deep overhangs, stone entry porch.

## Match decision

score36 dist4m margin16; 673m2 L footprint.
Chosen GERS `367e3556-bbc4-447c-a0da-0c0b16400fde` v2, score 36.2, dist 3.8 m,
area 673 m², margin 16.6, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.462803840637207, name None, evidence ['dist 3.8m'].
Anchor = footprint ring vertex-mean (-106.00142199999999, 39.22468275), never the NRHP point [-106.00138021399994, 39.22469969100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.3×30.3 m block (u at -34.4°, front +v), gable_u roof, 2 stories.
2. Openings/features: 8 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 9.6 m — Overture 5.46m below eave; form-based.
Gaps/inference: L simplified rectangle. Mapillary not used.

## Judge reviews

# Independent judge — 07001395 Fairplay Hotel (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: L hotel filled to rectangle under dominant clipped-gable roof; stone entry porch token at corner, shingle walls/deep overhangs weak, windows tiny
footprintProblem: none — L-plan filled to rectangle
