---
nrhp_ref: '89000129'
name: US Post Office--Bonners Ferry Main
state: idaho
county: boundary
city: Bonners Ferry
address: 215 First
gers_id: 3294f1a1-2ddf-4208-ab44-f8272728c63a
overture_version: 3
status: finished
held_reason: null
lon: -116.312862338
lat: 48.696447225
eave_height_m: 10.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000129
sculpt: sculpt.py
anchor:
  lon: -116.312862338
  lat: 48.696447225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002781728005145dc081fb4b9c265948408c01c8bf05145dc0326c393c29594840b446f3b608145dc027aa12c0285948405b4645f707145dc0c65eded220594840ff8062bf02145dc01871a6ae215948406401b8fe02145dc0f3604150245948407a1d71c806145dc0e87008b0235948403ebd080907145dc0bd5bb45b265948402781728005145dc081fb4b9c26594840
  bbox:
  - -116.3130319
  - 48.6963142
  - -116.3126677
  - 48.6965709
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 89000129 — US Post Office--Bonners Ferry Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; rear dock/skylight simplified. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

Classical Revival two-story raised-basement red brick post office front west First St 7 bays flat symmetrical, sandstone pilasters water table belt course architrave/frieze cornice, granite steps/landing/buttresses lanterns, double doors 6-light transom, 6/6 windows sandstone sills/panels, south Kootenai 6 bays, north L/U plan rear workroom loading dock skylight. Photo 1 viewed.

## Match decision

Corrected rematch score35.2 dist4.8m area389.2m2 L/U footprint matching nomination plan, margin over 17.4m candidate. Original point-in candidate was Gene's Tire Store ~100m east (matcher bug) rejected.
Chosen GERS `3294f1a1-2ddf-4208-ab44-f8272728c63a` v3, corrected score 35.2, dist 4.8 m,
area 389.2 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.312862338, 48.696447225), never the NRHP point
(-116.31287813699998, 48.696279667000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.0×23.7 m frame at 97°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 10.0 m / total 10.8 m from nomination form, stories and
photo proportion (Overture height 6.272247791290283). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Regular 7-bay front: tall equal 6/6 glass both floors between 8 sandstone pilasters with capitals, sandstone sills/lintels per bay, centred double-door bay.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Judge reviews

# Judge review — 89000129 US Post Office--Bonners Ferry Main

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2/3/4/3 = 3.0
Verdict: HELD
Largest discrepancy: Front 7-bay facade lacks its tall 6/6 window glass between sandstone pilasters; bays read as blank panels vs photo
footprintProblem: none

Rematch dist 4.8 m score 35.2, area 389.2 m2. Two-story raised-basement brick massing, pilasters/bands/cornice, granite steps/lantern, side windows, rear dock and skylight mass present; front opening regularity/identity fails, rear L/U simplified.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Tall 7-bay 6/6 glass both floors between 8 sandstone pilasters now matches photo; side rhythm regular, no regression.
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Rear L/U workroom, dock and skylight are simplified/inferred and entablature lettering is not modelled
footprintProblem: none
