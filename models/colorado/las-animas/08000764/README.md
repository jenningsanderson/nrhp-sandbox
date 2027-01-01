---
nrhp_ref: 08000764
name: Pleasant Valley School
state: colorado
county: las-animas
city: Branson
address: Co. Rd. 143 just S. of US Hwy 160
gers_id: 3d513f88-ae92-4994-9a99-7d159b2349aa
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.85072485
lat: 37.16153445
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000764
sculpt: sculpt.py
anchor:
  lon: -103.85072485
  lat: 37.16153445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009D6E34DB70F659C0A232B4F0AB9442400ECB55E270F659C04D70A076AE944240E3E313B273F659C0C5BAA761AE9442407187F2AA73F659C0197DBBDBAB9442409D6E34DB70F659C0A232B4F0AB944240
  bbox:
  - -103.8508115
  - 37.1614947
  - -103.8506382
  - 37.1615742
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000764 — Pleasant Valley School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: one-story rectangular stone WPA school hipped roof (less common), windows grouped south, undivided interior, isolated prairie, chimney.

## Match decision

score90 point-in only candidate; 130m2.
Chosen GERS `3d513f88-ae92-4994-9a99-7d159b2349aa` v4, score 90.0, dist 0.0 m,
area 130 m², margin 90.0, sources Microsoft ML Buildings, Overture height None, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-103.85072485, 37.16153445), never the NRHP point [-103.85076471499997, 37.161497420000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×8.5 m block (u at 1.0°, front +v), hip roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.4 m / total 5.6 m — one-story school form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 08000764 Pleasant Valley School (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/3.5/4 = 3.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: hipped stone school and chimney read correctly; grouped windows partly triangular/irregular and stone texture palette-only
footprintProblem: none
