---
nrhp_ref: '01001230'
name: Mount Ida Cities Service Filling Station
state: arkansas
county: montgomery
city: Mount Ida
address: 204 Whittington
gers_id: 914fff58-c983-43d2-a46d-decd3ce79230
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.63378343
lat: 34.55651325
eave_height_m: 3.7
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001230
sculpt: sculpt.py
anchor:
  lon: -93.63378343
  lat: 34.55651325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005781b5c5906857c02411757a394741405859db148f6857c02a166470394741405e5eca0a8f6857c045798b2c3e47414027e60fbc906857c03f749c363e4741405781b5c5906857c02411757a39474140
  bbox:
  - -93.6338362
  - 34.5564404
  - -93.6337306
  - 34.5565861
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001230 — Mount Ida Cities Service Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Mount Ida Cities Service Filling Station (c.1925): pentagonal frame building sheathed in brick covered with thin stucco-like material, Craftsman influences, continuous concrete foundation, metal hipped roof covering building + attached car canopy on brick pillars/piers toward Whittington St (SW facade), pressed-tin canopy ceiling; facade two large stationary 4-pane windows flanking entrance + single-light transom; SE side blank, rear sides blank with small c.2000 addition, NW side single 6-light window. Section 7 read; B&W photos viewed (canopy, pillars).

## Match decision

Chosen GERS `914fff58-c983-43d2-a46d-decd3ce79230` v4, score 90.0, dist 0.0 m,
area 151.2 m², sources Microsoft ML Buildings.
score 90.0 point-in-footprint, area 151.2 m2, margin 62.4; footprint includes canopy extent. Identity confident.
Anchor = footprint ring vertex-mean (-93.63378343, 34.55651325), never the NRHP point
(-93.63381307699996, 34.55645709500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.5×16.0 m frame (u at -0.8°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 3.7 m / total 5.4 m from nomination form and photo
proportion. Palette wall [0.9, 0.87, 0.8, 1], roof [0.5, 0.48, 0.45, 1], accent [0.4, 0.3, 0.22, 1], texture stucco.
Gaps/inference: Pentagon approximated as prism within rectangular ML footprint; canopy orientation to south inferred from SW facade/street. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 01001230 Mount Ida Cities Service Filling Station

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: one hipped roof spans the whole bbox including the car canopy, so canopy and pentagonal building merge into a single roof mass; pentagon is approximated within a rectangular ML footprint
footprintProblem: complex

Identity: definite point-in-footprint score 90, footprint includes canopy, 914fff58-c983-43d2-a46d-decd3ce79230.

Critique: Pentagonal prism, facade door flanked by large windows, blank sides, NW window, canopy brick pillars, rear addition and stucco palette convey the filling station. Pressed-tin canopy ceiling not visible/modelled. Regression/detail: openings sparse/regular, no invented signage/chimneys/dormers.
