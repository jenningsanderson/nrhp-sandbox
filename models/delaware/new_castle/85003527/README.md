---
nrhp_ref: '85003527'
name: Okolona
state: delaware
county: new_castle
city: Middletown
address: Rt. 429
gers_id: d80c5228-1510-4601-b896-f73020eda17e
overture_version: 1
status: finished
lon: -75.6305232875
lat: 39.4764004
eave_height_m: 9.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003527.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003527.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003527
anchor:
  lon: -75.6305232875
  lat: 39.4764004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001ff9de3a5ae852c00e30f31dfcbc4340f42b42565ce852c0d8bad408fdbc4340e8c2a3e85ce852c033ca8ee8f9bc4340b459f5b95ae852c098c349f5f8bc434084be4fb05ae852c06368d02bf9bc4340977730bd58e852c0ce948c52f8bc43402663c62558e852c0a337818efbbc4340a880c52b5ae852c008872870fcbc43401ff9de3a5ae852c00e30f31dfcbc4340
  bbox:
  - -75.6306707
  - 39.4763282
  - -75.6303801
  - 39.476472
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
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

# 85003527 — Okolona

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 1,3,5,7 viewed (5,7 are the excluded gambrel barn, not modelled). 'imposing three-story Italianate farm mansion of frame construction resting on a rubble stone foundation... center-passage plan with an original rear service ell... plain milled weatherboard... applied pilasters at the corners... four-over-four sash... central second-story window emphasized with sidelights and full pedimented entablature... third-story rooms under the low hipped roof illuminated by two-light windows piercing the frieze between Italianate consoles... open tetra-style porch or veranda' over central three bays. Photo 3: white 5-bay front, dark shutters, bracketed frieze; Photo 1: rear ell slightly lower, blank end wall with small 1-story gable appendage.

Match decision: Top candidate chosen: score 120.0, dist 0.0 m, area 253.1 m2, point-in-footprint, polygon-overlap 1.00. Similar nearby candidates (259.6 m2 at 11.5 m, 276.2 m2 at 22.4 m) rejected as the excluded agricultural buildings (gambrel barn Photos 5,7); footprint's two offset cubes read as main block + rear service ell. Identity confident.
Chosen GERS d80c5228-1510-4601-b896-f73020eda17e v1, score 120.0, dist 0.0 m,
area 253.1 m2, Overture height None, name None,
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint']. NRHP point [-75.63046564473935, 39.47641589925988] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6305232875, 39.4764004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: East main cube (5-bay south front, tetra-column porch over central 3 bays, pedimented center window, frieze windows, low hip) + west rear ell, slightly lower hip, side porch, small end appendage, chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   porches/columns/chimneys/cupola as documented; lettering not modelled.

Heights: eave 9.2 m, total 11.4 m. Main eave 9.2/hip ridge 11.0 m, ell eave 8.6 m from Photos 1,3 proportions (two full stories + frieze third story under low hip); no Overture height.
Uncertainties: Front assigned to south face of east cube from Photo 1 blank end wall + Photo 3 bay spacing; ell openings inferred; appendage use unknown.

## Judge reviews

# Judge — 85003527 Okolona (New Castle NJ28, separate critical judge, did not sculpt)

Final scores: 3.5/4/3.5/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Rear service ell is nearly as tall/large as the main cube, so the two low hips read as one oversize mass and the tetra porch/pedimented centre window are under-scaled, with no dark shutters.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC28) and candidate.gltf render (judge-scratch-NJ28 sheets; fresh renders for all but 86002917, whose cached render was used after renderer timeout). Flat renderer shows textured walls as tan with painter-sort triangles; materials judged from sculpt.py palette/texture, geometry from render + code. Separate critical judge NJ28, did not sculpt.

Justification: Massing: main cube + rear ell, both low hipped roofs, small end appendage and chimneys match Photos 1/3, but ell eave 8.6 m vs main 9.2 m is too close and roofs dominate. Openings: regular 5-bay south front, wider centre window/door, five frieze two-light windows and ell/rear registers are correct and regular; side walls largely blank as in Photo 1. Features: bracketed frieze band/consoles, corner pilasters, tetra-column porch and side porch present; pediment is only implied by the wider window and shutters are absent. Materials: white clapboard palette [0.92,0.90,0.84], dark roof/accent match weatherboard mansion. Footprint: point-in-footprint, overlap 1.00, two offset cubes read as main+ell; excluded gambrel barn correctly not modelled.

Identity confidence: high — point-in-footprint, main+ell form and Photo 1 blank end/appendage converge; nearby barn candidates correctly rejected.
