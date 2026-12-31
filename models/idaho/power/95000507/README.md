---
nrhp_ref: '95000507'
name: Bethany Deaconess Hospital
state: idaho
county: power
city: American Falls
address: 500 Pocatello Highway Ave.
gers_id: 8e2a0f9a-a726-483e-a7f2-77c566a9f43f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.848790575
lat: 42.78395695
eave_height_m: 5.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000507
sculpt: sculpt.py
anchor:
  lon: -112.848790575
  lat: 42.78395695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000846d1f4d50365cc0dcb529c35d644540ce7cbdb156365cc08b259b6159644540f8a57ede54365cc0f302eca353644540e43675794e365cc044937a0558644540846d1f4d50365cc0dcb529c35d644540
  bbox:
  - -112.8490414
  - 42.7838025
  - -112.8485397
  - 42.7841114
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: wrong-shape
---

# 95000507 — Bethany Deaconess Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; rectangular footprint fills H-plan notches, modelled H within it. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

107x57ft three-bay one-story raised-basement brick hospital, modified H plan facing north, center side-gable bay shed dormer, full-story portico sweeping shed roof square wood pillars 12 concrete stairs paired doors sidelights transom, east/west front-gable wings stucco gable ends exposed beams/rafters wide eaves, 1/1 sash concrete sills brick-header lintels, Chicago windows east/south, square brick chimney. Photo 1 viewed (view south, trees obscure).

## Match decision

Corrected rematch score90 point-in-footprint area752m2 35.3x21.4m vs nomination 32.6x17.4m; ML/OSM rectangle fills H notches and overstates depth, flagged. Original candidates ~112m east rejected (matcher bug).
Chosen GERS `8e2a0f9a-a726-483e-a7f2-77c566a9f43f` v2, corrected score 90.0, dist 0.0 m,
area 752.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-112.848790575, 42.783956950), never the NRHP point
(-112.84894488399999, 42.78390763300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.3×21.4 m frame at 24.9°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.0 m / total 7.8 m from nomination form, stories and
photo proportion (Overture height 4.322669982910156). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Historic 107x57 ft (32.6x17.4 m) inset in rectangular ML footprint; deep H notches front/rear; front-gable wings with stucco (trim) gable ends, exposed beam/rafter tails; Chicago windows on sides, regular 1/1 elsewhere; single sweeping portico shed on square pillars.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Chicago windows rebuilt as three lights, basement/portico base now brick with thin water-table (were large pale slabs), basement sash added on sides. Cap: rectangular ML footprint fills modified-H notches vs 107x57 ft envelope (wrong-shape). `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 95000507 Bethany Deaconess Hospital

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Rectangular ML footprint (752 m2) fills the modified-H notches vs 107x57 ft (567 m2 envelope); wing roofs read hipped/pyramidal not front-gable
footprintProblem: wrong-shape

Point-in-footprint dist 0.0 m, identity secure. Center portico with pillars/steps, shed dormer, chimney and three-bay H intent present; Chicago windows and regular 1/1 rhythm largely missing/sparse, stucco gable ends and exposed beams not distinguished, portico roof fragmented. Photo obscured by trees.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Front-gable wings, stucco gable ends, H notches and single portico shed fix prior roof/portico errors; no silhouette regression.
Final scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Rectangular ML footprint (752 m2) still fills modified-H notches vs 107x57 ft envelope despite historic inset; basement/Chicago-window panels read as large pale slabs and sash is sparse
footprintProblem: wrong-shape

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Three-light Chicago windows and brick basement fixed and H-plan reads, but rectangular ML footprint fills modified-H notches vs 107x57 ft envelope
footprintProblem: other
