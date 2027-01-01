---
nrhp_ref: 11000877
name: Steamboat Apartments
state: colorado
county: routt
city: Steamboat Springs
address: 302 11th St.
gers_id: f1dc33eb-a4b3-4567-a3e2-180e8e02ff54
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.8355835
lat: 40.489733975
eave_height_m: 3.1
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000877.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000877.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000877
sculpt: sculpt.py
anchor:
  lon: -106.8355835
  lat: 40.489733975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007BAD3A6178B55AC011DCED1FB03E4440A95379967BB55AC070B0DC77B13E4440671C34057CB55AC09B215514AF3E44403976F5CF78B55AC0D10C3DBDAD3E44407BAD3A6178B55AC011DCED1FB03E4440
  bbox:
  - -106.8356946
  - 40.4896771
  - -106.8354724
  - 40.4897909
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000877 — Steamboat Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; main-building photo not viewed (garage photo in Text PDF), text-only for form)

Section 7 read; Text PDF photo viewed was garage, main building text-described: single-story apartment building nearest 11th St 24x64ft, concrete slab, lower red brick veneer, upper stained brown vertical board-and-batten, metal belt course, inverted-pitch asphalt butterfly roof wide overhangs exposed rafter tails, three solid wood doors north elevation. Second identical building east not modelled.

## Match decision

score90 point-in-footprint margin55.6; 144m2/17.2x8.4m vs documented 143m2 19.5x7.3m — excellent area fit.
Chosen GERS `f1dc33eb-a4b3-4567-a3e2-180e8e02ff54` v1, score 90.0, dist 0.0 m,
area 144 m², margin 55.6, sources OpenStreetMap, Overture height None, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.8355835, 40.489733975), never the NRHP point [-106.83563278099996, 40.48973225700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.2×8.4 m block (u at -15.3°, front +v), butterfly roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.1 m / total 4.4 m — one-story butterfly roof form; total is eave high edges.
Gaps/inference: brick/board-and-batten split by band; rafter tails omitted. Mapillary not used.

## Judge reviews

# Independent judge — 11000877 Steamboat Apartments (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/2.5/2.5/3.5/4.5 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: butterfly roof reads but with a notch/hole at ridge; three north doors and brick/board-and-batten split with exposed rafter tails sparse vs text
footprintProblem: none
