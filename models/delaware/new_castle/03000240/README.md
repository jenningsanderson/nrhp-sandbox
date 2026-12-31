---
nrhp_ref: '03000240'
name: Delaware Academy of Medicine
state: delaware
county: new_castle
city: Wilmington
address: 1925 Lovering Ave.
gers_id: ded3b656-6fbb-42eb-bbb0-d5e70159d42c
overture_version: 2
status: finished
lon: -75.56155685
lat: 39.7623387
eave_height_m: 7.6
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000240
anchor:
  lon: -75.56155685
  lat: 39.7623387
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003fa31930ede352c0907351e394e1434050ee2d9befe352c0463f1a4e99e14340e2282fe8f3e352c01486b7bd93e14340d2dd1a7df1e352c05dbaee528fe143403fa31930ede352c0907351e394e14340
  bbox:
  - -75.5617619
  - 39.7621864
  - -75.5613518
  - 39.762491
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 03000240 — Delaware Academy of Medicine

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: historic 35x(40+23)ft, metal hip, 2 chimneys, loggia/Palladian north, fanlight west door; 1958 60x60ft flat-roof addition set back 3ft. Photos west facade/door viewed.

Identity confidence: high (exact name + dimensional convergence). Chosen GERS ded3b656-6fbb-42eb-bbb0-d5e70159d42c v2,
score 48.2, dist 16.8 m, area 578.6 m2,
Overture height 7.96439266204834, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Delaware Academy of Medicine",
evidence ['dist 16.8m', "name-sim 1.00 'Delaware Academy of Medicine'"]. NRHP point [-75.56118511799997, 39.762434796000036] (never the anchor).
Match decision: Top exact-name candidate kept (48.2, 16.8 m, 578.6 m2); 29.3x19.6 m rectangle matches 10.7+18.3 m section widths and 19.2 m depth. Unnamed fragments rejected.
Anchor = footprint ring vertex-mean (-75.56155685, 39.7623387), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/parapets/chimneys/porches as documented; lettering not modelled.

Heights: eave 7.6 m, total 9.9 m. 2 storeys+basement both sections; historic eave 7.6 m, metal hip ridge 9.9 m (Photos), addition flat roof 7.9 m; Overture height 7.96 m agrees with addition/eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge — 03000240 (New Castle tranche NJ1, independent judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/4 = 3.6
Verdict: PASS
Largest discrepancy: West/rear fenestration is approximate and the addition's centre door overlaps a centre window; chimneys overshoot the stated total height.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, no category <3, footprint >=3). Judged against cached nomination Text/Photos (cache-NC1) and candidate.gltf render in judge-scratch-NJ1/03000240.png. Note: flat renderer shows textured walls as tan and painter-sort artifacts on large roof triangles; materials judged from sculpt.py palette/texture, geometry from render + code.

Justification: Massing: historic block with metal hip roof plus set-back flat-roof 1958 addition matches Sec.7 and north/west photos; proportions and 2-storey heights are right, chimneys (to 11 m) are tall. Openings: north loggia arch with Ionic columns, Palladian window above, blind side bays, west fanlight door and regular addition/south/east windows; west bay count is inferred and addition centre door/window overlap. Features: stringcourses, marble/white-stone cornices, steps and two chimneys present. Materials: salmon/dark brick palette, grey metal hip, stone trim match. Footprint: 29.3x19.6 m rectangle converges with historic 35 ft + 60 ft addition widths and depth.

Identity confidence: high — exact Overture name, address and dimensional convergence.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
