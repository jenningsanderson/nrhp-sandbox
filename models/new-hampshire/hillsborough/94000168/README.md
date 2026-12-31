---
nrhp_ref: 94000168
name: Carpenter, Frank Pierce, House
state: new-hampshire
county: hillsborough
city: Manchester
address: 1800 Elm St.
gers_id: 78283fc3-5ad5-4c8a-84e0-6fe36e67d177
overture_version: 2
status: held
lon: -71.465561671
lat: 43.004794304
eave_height_m: 7.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000168
sculpt: sculpt.py
anchor:
  lon: -71.465561671
  lat: 43.004794304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000000de4349fcedd51c033c8b83d9c80454008e2e1e2cddd51c009771d609c804540498c54cecddd51c0dab0016c9b8045401523a69fcbdd51c0c8fd58d29b804540f191de81cbdd51c07bd6daa09b8045409e65715acbdd51c06366fa809b804540981b672ecbdd51c0d4ab12769b80454092d15c02cbdd51c06366fa809b80454009055bdbcadd51c01096b1a19b804540e67393bdcadd51c05dbd2fd39b8045400fdc37adcadd51c0ce5e6c109c804540b0bcf5abcadd51c027beda519c804540fdb561b9cadd51c02d1fee8f9c8045406308a5d4cadd51c0ce44c7c49c8045406e579ef6cadd51c00f3455e69c804540ce8de909cbdd51c0dfafb8ee9c804540d4a9e111cbdd51c027005a4e9d804540392dd38acadd51c003b4ad669d804540c2f9d4b1cadd51c01a4c68379f804540e514d33bcbdd51c0a9d83d1e9f804540c8e41e5ccbdd51c04397cba1a08045408bf1ab83cddd51c01389f83da080454085d5b37bcddd51c049b65fe39f8045406c5f9be8cedd51c05b971aa19f8045400de4349fcedd51c033c8b83d9c804540
  bbox:
  - -71.4657537
  - 43.0047431
  - -71.4654872
  - 43.0049021
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-7): assumptive nearest footprint
  dist 12.9m score 27.1, turret-arc outline convergence only, footprint fit 3 (JUDGE
  stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-7): assumptive nearest
    footprint dist 12.9m score 27.1, turret-arc outline convergence only, footprint
    fit 3 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000168 — Carpenter, Frank Pierce, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1891 Queen Anne 2.5-story modified square plan, SE 3-story sandstone turret conical slate roof copper finial, SW angular gabled bay, broad rear hipped extension, 1st story sandstone, 2nd stucco/half-timber, steep half-hip slate roof dormers east+south, boxed modillion cornice, 3 brick chimneys, east hip-roof porch sandstone parapet grouped Doric columns, north porte-cochere, carriage house behind is second contributing building not in footprint.

## Match decision

assumptive: nearest <=25m (12.9m, score 27.1), office class, turret-arc outline matches SE turret, others >250m; identity_held. Chosen GERS `78283fc3-5ad5-4c8a-84e0-6fe36e67d177` v2, score 27.1,
dist 12.9 m, area 287.7 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.465561671, 43.004794304), never the NRHP
point (-71.46533450699997, 43.00476205900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 7°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.
4. Judge gate: 3/3/3/3/3 = 3.00, HELD. Largest discrepancy: SW angular gabled bay and stucco/half-timber second story missing; no turret finial.
5. Fix round: SW angular (three-face) gabled bay added with sash on all faces; stucco + half-timber second story (light stucco band, dark timber uprights/rail on south+east) over sandstone first story; copper finial on turret cone; south windows moved onto actual wall planes (main/rear-extension), porch columns grouped in triples. Saved as `rounds/stage-5.gltf`; awaiting re-judge (JUDGE.md untouched).

Heights eave 7.8 m / total 12.6 m. Eave 7.8/total 12.6m turret cone: 2.5-story + 3-story turret photo proportion; Overture height 7.5m corroborates eave.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 94000168 Carpenter, Frank Pierce, House
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: SW angular gabled bay and stucco/half-timber second story are missing; add both and a copper finial on the turret cone.
footprintProblem: unsure-match
SE round turret with conical roof, hipped main/rear blocks, east porch and north porte-cochere give the right silhouette.
Openings are a generic regular grid on all elevations; turret window boxes protrude as blocks rather than curved sash.
Dormers, three chimneys and modillion band present; grouped Doric porch columns reduced to three singles.
Identity scrutiny: assumptive 12.9 m match, but turret-arc outline and isolation (>250 m to rivals) support it; capped at 3.

## Re-judge after stage 5
Re-judge scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Openings remain a generic regular grid on north/west/east and turret window boxes protrude as blocks; break the grid and curve/recess turret sash.
footprintProblem: unsure-match
SW angular three-face gabled bay, stucco/half-timber second story over sandstone first story, copper turret finial, south windows on actual wall planes and grouped porch columns all land.
Minor regression: the half-timber rail crosses the south/east sash mid-height and should be broken between windows; net improvement from prior mean 3.00, still below pass bar.
