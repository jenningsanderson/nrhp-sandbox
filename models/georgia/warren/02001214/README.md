---
nrhp_ref: '02001214'
name: Warrenton Gymnasium--Auditorium
state: georgia
county: warren
city: Warrenton
address: 304 S. Gibson St.
gers_id: 2815bae6-c13d-43bb-abae-582fe9137686
overture_version: 3
status: finished
held_reason: null
lon: -82.66143067
lat: 33.40395548
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001214
sculpt: sculpt.py
anchor:
  lon: -82.66143067
  lat: 33.40395548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008322cca351aa54c0e1c7e248b1b3404071e5ec9d51aa54c0258ada47b8b34040b506a51e58aa54c031c2ca57b8b3404091a3ef2458aa54c05840fc57b1b340408322cca351aa54c0e1c7e248b1b34040
  bbox:
  - -82.6616299
  - 33.4038478
  - -82.6612315
  - 33.4040632
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001214 — Warrenton Gymnasium--Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1937 Neoclassical Revival brick gymnasium-auditorium, rectangular, dominant east portico/pediment with four Ionic pilasters, three double doors with fanlight transoms, circular gable vent, seven large round-arch 6/6 windows each north and south facade, west rear quarter-circle gable vents, four main-level 6/6 windows, basement windows/exits, rear chimney, asphalt roof. Photos 1-4 viewed.

## Match decision

Chosen GERS `2815bae6-c13d-43bb-abae-582fe9137686` v3, score 90.0, dist 0.0 m,
area 870.8 m², sources OpenStreetMap, Microsoft ML Buildings, margin 66.1.
score 90.0 point-in-footprint, dist 0, area 870.8 m2, margin 66.1; 36.9x23.6 m rectangle matches gym hall.
Anchor = footprint ring vertex-mean (-82.66143067, 33.40395548), never the NRHP point
(-82.66138228799997, 33.40395005800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 7.0 m / total 9.8 m. Eave 7m/ridge 9.8m from tall single-volume gym and photos; Overture height 4.98m rejected as under-read.
Palette WALL [0.58, 0.34, 0.27, 1] / ROOF [0.25, 0.25, 0.27, 1] / ACCENT [0.9, 0.88, 0.83, 1],
texture brick, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 02001214 (Georgia j-ga11, independent judge, local only)

Scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: east portico pediment is a flat entablature slab on freestanding columns against Photos 1/4 showing a triangular pediment on four Ionic pilasters, and the gable roof pitch is shallow for the 23.8 m span
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Rectangular brick gymnasium mass with gable roof, seven large round-arch 6/6 windows each north/south facade, three double doors with fanlight transoms, circular gable vent, west main-level windows/exits and rear chimney match Section 7 and Photos 1-4 in count and rhythm. Brick/asphalt palette is right and identity is secure (score 90, point-in, 870.8 m2 rectangle). Deductions: pediment/pilaster form as above, west quarter-circle gable vents and basement windows omitted, roof rise (7.0 to 9.8 m) reads shallow in render.
Regression/detail check: seven-bay side rhythm regular and symmetrical, fanlights/circular vent present, chimney present, no signage/dormers invented. Stage-3 portico/band/chimney additions are evidence-based; fixing pediment form is a refinement, not a regression.
