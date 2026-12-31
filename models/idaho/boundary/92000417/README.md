---
nrhp_ref: '92000417'
name: North Side School
state: idaho
county: boundary
city: Bonners Ferry
address: 218 W. Commanche
gers_id: 6300c4f4-1f46-4602-8277-d8468f1c73d8
overture_version: 1
status: finished
held_reason: null
lon: -116.3154916
lat: 48.702998
eave_height_m: 10.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000417
sculpt: sculpt.py
anchor:
  lon: -116.3154916
  lat: 48.702998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ee36b9292f145dc0d7b49c95fe59484045e6dbcc32145dc036ebe7a8fe594840e6dda2dd32145dc06f72ae17f95948408f2e803a2f145dc00f3c6304f9594840ee36b9292f145dc0d7b49c95fe594840
  bbox:
  - -116.3156046
  - 48.7029119
  - -116.3153786
  - 48.7030841
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 92000417 — North Side School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; named footprint 31.2m from NRHP point, nearer unnamed candidate rejected by name/size. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

1914 Classical Revival two-story brick school high basement flat roof curved parapet over entrance bay, faces southeast, left bay three double banks 6/6 windows each floor, right narrower outset entry/stair bay double doors sidelights transom flat shelter roof four oversized brackets, inscription panels, rear similar fenestration fire escape SW, later deck/garage NE not modelled. Photo 1 viewed from southwest (entry bay).

## Match decision

Corrected rematch: named 'North Side School' score33.8 dist31.2m area306.4m2 16.6x19.0m chosen by exact name identity; nearer unnamed 193.5m2 at 9.8m rejected (likely later garage/deck or neighbour, no name, smaller than two-story school footprint). Assumptive flagged, score just below 34.
Chosen GERS `6300c4f4-1f46-4602-8277-d8468f1c73d8` v1, corrected score 33.8, dist 31.2 m,
area 306.4 m², sources OpenStreetMap, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.315491600, 48.702998000), never the NRHP point
(-116.31495978099997, 48.70312925700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.6×19.0 m frame at 0°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 10.5 m / total 11.5 m from nomination form, stories and
photo proportion (Overture height None). Palette/texture `brick` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Left bay three double banks of 6/6 per floor; entry bay triple windows at both upper levels plus sidelights; finer stepped curved parapet with coping; larger inscription panels (lettering not modelled); fire escape grounded with posts/landing.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Judge reviews

# Judge review — 92000417 North Side School

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Entry-bay triple windows and left-bay three double banks are reduced to single/double dark openings; curved parapet and inscription panels barely read
footprintProblem: none

Named footprint name-sim 1.00 at dist 31.2 m (nearer unnamed candidate correctly rejected by name/size), identity secure. Brick two-story high-basement block, outset entry/stair bay, shelter on brackets, steps and flat roof match photo from southwest; fire-escape steps float, side/rear fenestration sparse.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Left-bay three double banks and entry-bay triples at both upper levels restore photo rhythm; shelter/steps grounded, no window regression.
Final scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Curved parapet/inscription panels still barely read at distance and grounded fire-escape posts read lamp-like; named footprint is 31.2 m from NRHP point
footprintProblem: none
