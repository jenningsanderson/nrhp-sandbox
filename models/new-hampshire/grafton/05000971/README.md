---
nrhp_ref: 05000971
name: Chapel of the Holy Cross
state: new-hampshire
county: grafton
city: Holderness
address: 45 Chapel Ln.
gers_id: a1d8e807-583d-41c7-bddb-e12e69d1f570
overture_version: 2
status: finished
held_reason: null
lon: -71.67517293750001
lat: 43.7586361
eave_height_m: 6.8
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000971.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000971.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000971
sculpt: sculpt.py
anchor:
  lon: -71.67517293750001
  lat: 43.7586361
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000093df47da32eb51c03489d57a1ae1454099b624ac32eb51c0c1ad16331de14540d1d09a7a38eb51c0c7c672011ee14540965929a938eb51c0e6a3d6451be14540847ea65e37eb51c0ec7ab3171be14540cc892c8837eb51c01df11aaa18e1454020d6766e35eb51c05f56725f18e14540d9caf04435eb51c081de65d01ae1454093df47da32eb51c03489d57a1ae14540
  bbox:
  - -71.6753333
  - 43.7585563
  - -71.6749678
  - 43.7587282
publishable: true
footprint_problem: merged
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
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000971 — Chapel of the Holy Cross

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1884 Gothic brick chapel, granite foundation, slate roofs: tall 1-story 7-bay main block E-W, east gable large stained-glass window, west gable two tall lancets + buttress + ridge chimney, buttresses N/S, lancet then double trefoil windows, wooden west entrance porch with Celtic cross, brick east entrance wing, 3-story square tower S with paired lancets, narrow 2nd-story lancets, triple louvered belfry, broach spire with cross, hip-roof organ wing N. Photo 1 (S side, tower right) viewed.

## Match decision

Confident: a1d8e807 score 80.8, 9.2 m, 350.2 m2, OSM name 'Chapel of the Holy Cross' exact; rejected Webster Dormitory candidate by name. South porch/entrance/tower merged into one south projection in outline; modelled within it.
Chosen GERS `a1d8e807-583d-41c7-bddb-e12e69d1f570` v2, score 80.8, dist 9.2 m,
area 350.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Chapel of the Holy Cross.
Anchor = footprint ring vertex-mean (-71.67517293750001, 43.7586361), never the NRHP point
(-71.67485701799995, 43.758675667000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -5°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.

Heights eave 6.8 m / total 17.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 05000971 Chapel of the Holy Cross
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: South porch/entrance/tower are merged into one projection; separate their masses within the outline.
footprintProblem: merged
Seven-bay brick nave, slate gable, buttresses, lancets, great east window and broach spire read correctly.
Tower paired/narrow lancets and triple belfry louvers are present; spire is somewhat squat versus photo.
Wooden west porch and organ wing are present but compressed by the merged south outline.
Exact-name footprint is confident; merged projection limits footprint fit, not identity.
