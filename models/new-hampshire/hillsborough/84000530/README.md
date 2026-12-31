---
nrhp_ref: 84000530
name: Bedford Town Hall
state: new-hampshire
county: hillsborough
city: Bedford
address: 70 Bedford Center Rd.
gers_id: 17db0291-3d81-49a9-ab2a-b94ccf9639b0
overture_version: 3
status: finished
held_reason: null
lon: -71.5154372
lat: 42.9465882
eave_height_m: 9.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000530
sculpt: sculpt.py
anchor:
  lon: -71.5154372
  lat: 42.9465882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c125b671fae051c08f06a6892d794540ac8bdb6800e151c07f5f6dd62a794540666ce866ffe051c0fec00b11267945407a06c36ff9e051c00f6844c428794540c125b671fae051c08f06a6892d794540
  bbox:
  - -71.51565
  - 42.9464742
  - -71.5152244
  - 42.9467022
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 84000530 — Bedford Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

1910 1.5/2-story clapboard town hall 95x53ft, granite foundation, pedimented west front on Bedford Center Rd, long elevation Church Rd; three-bay facade, four-column Roman Doric portico, entablature triglyphs/dentils, corner pilasters, central double doors with transom/sidelights, paired 8/2 windows above, single flanking, circular pediment window; N/S sides six bays, central four with paneled spandrels, 8/2 lower and arched tracery upper; rear five bays, basement sliding doors; two brick chimneys south roof slope, asbestos roof. Photo 1 (west+south) viewed.

## Match decision

Chosen 17db0291 v3 score74.1 dist15.9 area516.7 named Bedford Town Hall. Rejected 7d4cb24d Bedford Public Television Studio (23.9m, behind/east) and 7612e2fa large complex 65m.
Identity: confident: name-sim 1.00 'Bedford Town Hall', score 74.1, dist 15.9m, 31x16.9m footprint vs 95x53ft nomination (portico included).
Anchor = primary footprint ring vertex-mean (-71.515437200, 42.946588200), never the NRHP point [-71.51521769699997, 42.946407341000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at -73.0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 9.0 m / total 14.6 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84000530 Bedford Town Hall
Judge agent: separate judge
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Add triglyph/dentil entablature detail and strengthen pediment circular window/portico depth.
footprintProblem: none
95x53ft pedimented block with four-column west portico matches photo/nomination.
Three-bay front, paired central upper windows, six side bays with arched upper lights regular.
Circular pediment window, pilasters, entablature band and two south chimneys present.
White clapboard/asbestos-gray roof correct. Named footprint dimensions converge incl. portico.
Regression/detail: window regularity and silhouette details checked against NPS text/photos in render + sculpt.py; no signage modelled.
