---
nrhp_ref: 82001682
name: Gay, Alpheus, House
state: new-hampshire
county: hillsborough
city: Manchester
address: 184 Myrtle St.
gers_id: 0267485d-2db0-4a46-82e4-c399e20a0435
overture_version: 2
status: finished
lon: -71.45658484642857
lat: 42.99817971428571
eave_height_m: 7.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001682
sculpt: sculpt.py
anchor:
  lon: -71.45658484642857
  lat: 42.99817971428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000053a97e4a3add51c0c53c2b69c57f454011b4b8b53bdd51c0831f8b23c57f4540c48c3a843bdd51c061f3bbfac27f4540f3e2c4573bdd51c0316f1f03c37f45401d4b69473bdd51c08b8c0e48c27f4540293e3e213bdd51c0c6489b4fc27f4540dc2dc9013bdd51c0c177f6f0c07f45400c11267b3add51c0c7aaf70ac17f4540651470743add51c0745078bfc07f4540f5d48ff238dd51c0086c7308c17f4540dd92c1f638dd51c05693f139c17f4540c037972c38dd51c014008860c17f4540f5053e5038dd51c0907758f2c27f4540d8d825aa37dd51c0a8e73812c37f4540433058bb37dd51c0b40584d6c37f4540cc5eb69d36dd51c07eaa0a0dc47f45401a6f2bbd36dd51c0adfa5c6dc57f45404fb39b7436dd51c0faf3c87ac57f4540d263a59336dd51c0acc612d6c67f4540f15476b034dd51c0a0185932c77f454015fd46e034dd51c0cf4e0647c97f454073e5a21037dd51c06484a6dbc87f4540def7b9eb36dd51c082d19b40c77f4540dd674b0c38dd51c0236d3e09c77f45402517aded37dd51c0421658b6c57f4540e9b3a8f438dd51c05f2f0384c57f45406c4da90139dd51c00ce9f010c67f4540b8e4b8533add51c0474959d0c57f454053a97e4a3add51c0c53c2b69c57f4540
  bbox:
  - -71.4567694
  - 42.9980697
  - -71.4563409
  - 42.99833
publishable: true
held_reason: null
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

# 82001682 — Gay, Alpheus, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story Italian Villa frame, sand-painted flush boarding, granite foundation; four gable wings pinwheel from center, 3-story hip tower at south/west wing intersection with rusticated arched porch, paired arched tower windows, bracketed ogee cornice; square bay+balcony west gable, semi-octagonal bay south gable, open porch with segmental arches, arched attic windows. Photo: front/south, tower left, long wing right, chimneys.

## Match decision

Chosen GERS `0267485d-2db0-4a46-82e4-c399e20a0435` v2, score 90.0, dist 0.0 m,
area 406 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0, dist 0.0m point-in-footprint, 406m2; second candidate Chandler House 41.7m rejected by name/distance.
Identity: confident.
Anchor = footprint ring vertex-mean (-71.45658484642857, 42.99817971428571), never the NRHP point
(-71.45648464299995, 42.998199174000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 7°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.

Heights eave 7.2 m / total 12.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001682 Gay, Alpheus, House
Judge agent: separate judge
Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Raise/emphasize 3-story hip tower and open its rusticated arched porch (now solid trim box); add west balcony.
footprintProblem: none
Pinwheel wings, tower, bays and bracketed cornice are present, but render roofs merge and tower reads squat vs photo.
Arched openings are regular on south/west wings and paired in tower, matching Section 7 rhythm.
Semi-octagonal/square bays, porch columns, brackets and chimneys present; balcony and porch arches weak.
Sand flush-boarding palette correct. Point-in-footprint 406m2, confident match.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.
