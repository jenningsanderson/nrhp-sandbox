---
nrhp_ref: '07001334'
name: Phoenix Towers
state: arizona
county: maricopa
city: Phoenix
address: 2201 N Central Ave.
gers_id: 380f5975-1445-4a62-8de4-3d41aec49320
overture_version: 2
status: finished
held_reason: null
lon: -112.07319415
lat: 33.47167529
eave_height_m: 42.0
total_height_m: 44.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001334
sculpt: sculpt.py
anchor:
  lon: -112.07319415
  lat: 33.47167529
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f0000005135d5eeb2045cc0f788e29f63bc404004f74dabb2045cc05c68f86063bc4040b790ecb6b0045cc02789809e61bc40404d987a27b0045cc09f49511d61bc4040acb7bc28b0045cc06fb1474d60bc40406af6402bb0045cc0352905dd5ebc40409475ee2cb0045cc0b292a0095ebc4040f3075e88b0045cc0a6fe8bb15dbc4040b65906e6b2045cc054200e6d5bbc4040bd923f73b1045cc03f7a1e3757bc404006ef50b9ae045cc0082ddad259bc404060f536ecad045cc0aa166c7e57bc4040f55b85deac045cc0bb95ca8058bc4040a2180fa5ac045cc01afa27b858bc4040a2a24511ad045cc01f9dbaf259bc4040f5a33c4eac045cc031c0f4ac5abc4040b96e4a79ad045cc017ceda125ebc404024f1f274ae045cc0a74643215dbc40404799c3a4ae045cc0298183ac5dbc404006d847a7ae045cc06a7e463360bc40404db5bbacae045cc0e66be05861bc40401eec037fae045cc0c2d77c0162bc4040420d3a7cad045cc0abf70ac160bc4040374eaf39ac045cc0c1e5b16664bc40406ceba7ffac045cc0bac61d2565bc4040fb04508cac045cc0b45fd27366bc4040a7d2aaf1ad045cc01234c1cb67bc404053ffc5d8ae045cc0b4c12e2f65bc4040e1c7e248b1045cc0fb95ce8767bc40402e066a8cb1045cc095b6b8c667bc40405135d5eeb2045cc0f788e29f63bc4040
  bbox:
  - -112.0734212
  - 33.4714116
  - -112.0730118
  - 33.4719176
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 07001334 — Phoenix Towers

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed where digitized)

1957 Modern high-rise, elongated X plan oriented N-S, 14 floors (12 residential) + roof terrace, four wings angling E/W from central block, projecting concrete balcony ledges/awnings with metal railings, unclad concrete columns, light-pink concrete block walls, aluminum double-hung/fixed windows, curved west lobby with cantilevered slab, flat elastomeric roof. Photos PDF viewed.

## Match decision

Chosen GERS `380f5975-1445-4a62-8de4-3d41aec49320` v2, score 55.0, dist 10.0 m,
area 1192.0 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate 30.0.
score55 dist10m area1192m2 name-sim 1.00 'Phoenix Towers'; X footprint 38x56m fits documented plan. Overture height 21.4 rejected vs 14 floors.
Anchor = footprint ring vertex-mean (-112.07319415, 33.47167529), never the NRHP point
(-112.07323735299997, 33.47135190600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.

Palette wall [0.84, 0.72, 0.66] / roof [0.75, 0.72, 0.68] / dark glass [0.08, 0.11, 0.15],
texture ashlar. Heights eave 42.0 m / total 44.1 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 07001334 Phoenix Towers (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF digitized and viewed. Identity confident: named footprint, X plan convergence.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 4.0/3.0/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Openings are sparse for a 14-floor residential tower (three windows per wing end and one side window per wing per floor) and balconies are continuous ledge slabs without individual railings/divisions
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Elongated X plan with four angled wings, central block, flat pale roof/parapet, per-floor balcony ledges on all wings, curved west lobby cylinder with cantilevered slab, and 42-44 m height correctly reject the Overture height and match the named footprint. Light-pink wall palette is right; ashlar TEXTURE is a poor match for concrete block and is ignored by the renderer in any case. Dark glass is the only accent.

## Regression + detail check

Regression/detail: balcony ledges, lobby and roof terrace parapet are evidenced defining features; no unevidenced towers/cupolas. Window regularity is clean but under-counted, hence openings 3. Pool house/cooling towers are absent but are secondary to the tower. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.
