---
nrhp_ref: '87001342'
name: South Beaver School
state: arizona
county: coconino
city: Flagstaff
address: 506 S. Beaver St.
gers_id: 36d40a63-ec95-43b2-a802-2e5aa2a3a33a
overture_version: 2
status: finished
held_reason: null
lon: -111.6524421
lat: 35.19197997
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001342
sculpt: sculpt.py
anchor:
  lon: -111.6524421
  lat: 35.19197997
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000088403f9dbce95bc0beeb7df497984140fbfc9c27c3e95bc09eacbdf49b984140dc8fca03c7e95bc09b406c448b984140efd819f0c3e95bc07870c16389984140a9914c3dc1e95bc0a20c553195984140ecd401b5bde95bc014a05c099398414088403f9dbce95bc0beeb7df497984140
  bbox:
  - -111.6527719
  - 35.1916928
  - -111.6521371
  - 35.1922594
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001342 — South Beaver School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (text+photos)

Section 7 + photo viewed: South Beaver School, 2-story volcanic malpais stone, approx 132x59 ft main, concrete sill courses both floors, multipaned steel casements inset with concrete lintels, gable roof asphalt shingles ridge N-S, front double door + large window above, 1946 1-story gym + primary wing at north forming L, boiler flue on north wall.

## Match decision

Chosen GERS `36d40a63-ec95-43b2-a802-2e5aa2a3a33a` v2, score 51.6, dist 5.0 m,
area 1458.8 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name Beaver Street School.
Score 51.6, dist 5.0 m, name 'Beaver Street School', area 1458.8 m2 = main+gym/wing L. Margin large.
Identity: identity confident; L footprint decomposition inferred.
Anchor = footprint ring vertex-mean (-111.65244210, 35.19197997), never the NRHP point
(-111.65251039199995, 35.19172443100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -110.84°,
   u -26.1..34.4 m, v -19.0..20.0 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.

Palette wall [0.2, 0.18, 0.17, 1] / roof [0.3, 0.29, 0.3, 1] / accent [0.55, 0.62, 0.66, 1], texture stone —
from evidence materials, not generic tan. Heights eave 7.0 m / total
10.0 m. Main eave 7.0/total 10.0 m two-story school + photo; Overture 6.30 m is below ridge.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 87001342 South Beaver School

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3.5/4/3.5/4/3.5 = 3.70
Verdict: PASS
Largest discrepancy: L decomposition inferred: 1946 gym/primary wing modelled as a long gabled leg whose exact junction/roof relationship to the 132x59 ft main block is not proven by the photos
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photos: 2-story volcanic malpais stone school, concrete sill courses, multipaned steel casements with concrete lintels, gable roof, front double door with large window above, 1946 1-story gym/primary wing forming an L, boiler flue. Model matches main-block dimensions, two-floor bay rhythm, sill bands, central door/window and dark stone palette. Lintels are not modelled and the flue rises above the stated total height.

Regression/detail: window bays regular on both floors, no invented dormers/signage; chimney/flue present but overs tall. Complex footprint, fit still adequate.
