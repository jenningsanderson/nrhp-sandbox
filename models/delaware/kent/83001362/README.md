---
nrhp_ref: '83001362'
name: J. F. Betz House
state: delaware
county: kent
city: Kenton
address: DE 6
gers_id: 891bdc1a-364d-41e1-bbad-44294b6f0872
overture_version: 1
status: finished
lon: -75.67496615454546
lat: 39.28242810909091
eave_height_m: 6.3
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001362
anchor:
  lon: -75.67496615454546
  lat: 39.28242810909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003acb2c4231eb52c08dd7176426a4434045a1c09632eb52c07fd5366a2aa44340b0ad9ffe33eb52c044a9184229a44340fed7b96933eb52c087e6954627a44340335ea91d34eb52c06fec7eba26a44340fed7b96933eb52c0b285200725a44340635babe232eb52c0f3a2c04c25a443406f3777aa32eb52c0cf70b9b024a44340529731aa31eb52c046a11b5025a44340b7007ed731eb52c0c9db5bdb25a443403acb2c4231eb52c08dd7176426a44340
  bbox:
  - -75.6750559
  - 39.2823697
  - -75.6748815
  - 39.2825444
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 4e6d4970-99a8-433b-b68d-cc53d0ad9ec8
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001362 — J. F. Betz House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1324: north side Route 6; '3-bay, double-pile, 2-story frame', gable roof pierced by central cross gable, heavy box cornice partial returns dentils brackets, cross-gable narrow 1/1 round-arch window, corner boards as pilasters, 2/2 windows wide architrave/cornice heads, one-bay entrance porch, wide double door five-light transom sidelights, rear wing low hipped roof 6/6 windows. Photos: south facade cross gable+porch, SE view rear wing east with side porch, end chimneys.

MATCH: REASSIGNED to named OSM candidate: top ML 6409938f 227.9m2 score58.9 dist11.1m and neighbours 233e4503/b370ed7f sit in farm complex north of NRHP polygon point; house is on north side of Route 6 with outbuildings behind (north), named 'J. F. Betz House' polygon 181m south toward road, complex outline = main block+center porch+rear wing, fits form. Identity high (name+form+road position).
Chosen GERS 891bdc1a-364d-41e1-bbad-44294b6f0872 v1, score 47.9, dist 177.1 m, area 170.8 m2, Overture height None, sources ['OpenStreetMap'], name J. F. Betz House, evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.71 'J. F. Betz House'"]. NRHP point [-75.67440271490858, 39.28408520752956] (never the anchor).
Anchor = footprint ring vertex-mean (-75.67496615454546, 39.28242810909091), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.3 m, total 9.9 m. Eave 6.3/ridge 9.1m, chimneys 9.9m from Photos proportions (2-story+cross gable); no Overture height on named candidate.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: named polygon includes porch; wing width from polygon, side porch on wing not in outline omitted.

5. Stage-5 fix (judge KJ7, 3.3 HELD): replaced hip-dormer-like cross gable with a true ridge-piercing central cross gable flush with the south facade (triangular gable wall, roof planes to a ridge running back through the main ridge, round-arch window retained) and the pitched shed porch roof with a flat entablature porch (deep dentil frieze slab + thin cap, columns raised to it). Render checked against stage 3 and the south-facade/SE photos: cross-gable silhouette and flat porch now match; windows remain regular, no added complexity. Awaiting re-judge.

## Judge reviews

Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Central cross gable is modelled as a hip-roofed dormer and the entrance porch has a pitched shed roof, versus the true ridge-piercing cross gable and flat entablature porch in photos.
footprintProblem: none

Independent critical judge (KJ7, did not sculpt). Rendered candidate.gltf and compared with cache-K8 nomination text/photos (south facade cross gable+porch, southeast view with rear wing and its side porch).
Justification: Massing/roof 3.5 — 2-story 3-bay double-pile main block, gable roof and lower hipped rear wing broadly correct; cross-gable/porch roof forms above keep it from higher. Openings/bays 3.5 — regular 3-bay facade, wide double door, cross-gable round-arch window and 2/2 rhythm present; side/rear window counts partly invented and wing side porch omitted. Features 3.0 — brackets, box cornice, corner pilasters, porch columns/steps and end+wing chimneys present; dentils, elaborate window architraves/cornice heads, transom/sidelights and porch entablature missing/simplified. Materials/color 3.5 — light clapboard and grey roof appropriate. Footprint fit 3.0 — named polygon includes porch and wing; model follows it in extent, though wing width is polygon-derived and side porch lies outside outline.
Identity: high confidence — reassigned to named 'J. F. Betz House' polygon on north side of Route 6, outline (main+porch+rear wing) fits form; distant NRHP/farm-complex candidates correctly rejected. Regularity: windows regular, no regression; silhouette error is cross-gable dormer form, noted above.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 4.0/3.5/3.5/3.5/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Rear-wing side porch visible in the southeast photo is omitted, and window architraves/cornice heads plus door transom/sidelights remain simplified.
footprintProblem: none
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf and rendered fresh; compared with cache-K8 nomination text K-1324/photos (south facade, southeast view) and stage-3 render. Stage-5 fix addressed the prior largest discrepancy: hip-dormer-like cross gable replaced by a true ridge-piercing central cross gable flush with the south facade (triangular gable wall, roof planes to a ridge running back through the main ridge, round-arch window retained) and pitched shed porch roof replaced by a flat entablature porch with deep dentil frieze slab, thin cap and raised columns. Massing 4.0 (2-story 3-bay double-pile block, lower hipped rear wing), openings 3.5 (regular 3-bay rhythm, wide double door), features 3.5 (brackets, box cornice, corner pilasters, dentils, end+wing chimneys), materials 3.5 (light clapboard, grey roof), footprint 3.0 (named polygon includes porch/wing, model follows extent; wing width polygon-derived). Regression: windows regular, no added complexity without evidence, silhouette now matches photos. Identity: high (reassigned to named J. F. Betz House polygon on north side of Route 6, outline fits main+porch+rear wing; farm-complex candidates correctly rejected).
