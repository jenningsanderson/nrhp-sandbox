---
nrhp_ref: 97000594
name: Keystone Hotel
state: colorado
county: douglas
city: Castle Rock
address: 219 and 223 4th St.
gers_id: d74688e4-c1a5-4ee5-aefb-a7c1ee5932be
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.86031552727272
lat: 39.37359545454546
eave_height_m: 7.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000594
sculpt: sculpt.py
anchor:
  lon: -104.86031552727272
  lat: 39.37359545454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000177321a00c375ac002284696ccaf43402394089e0c375ac01cdb21b4d4af4340701173a40e375ac0465acfb5d4af43403a71dea40e375ac0ab0bd352d4af4340ec8bdf6f0f375ac040cba953d4af4340ec8bdf6f0f375ac0f994ad3fd3af4340d4a2998210375ac08e548440d3af43409e02058310375ac0774600dcd1af43401b214d0611375ac00c06d7dcd1af4340e580b80611375ac054d27943d0af43407a408f0711375ac0c166ca98ccaf4340177321a00c375ac002284696ccaf4340
  bbox:
  - -104.8604144
  - 39.373431
  - -104.8601451
  - 39.3736789
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000594 — Keystone Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; hotel storefronts, parapet. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Both primary facades have a uniformly coursed rhyolite ashlar exterior finish highlighted with a contrasting stone parapet cap, stringcourse that is continuous with the sills of the second story windows, and segmental relieving arches over second story windows. It is comprised of three storefront bays facing Fourth Street with a single recessed entry that leads upstairs to the upper floor residential apartments. The overall height of the first floor is approximately 13 feet;' the upper floor is rr J rr FOURTH STREET approximately 11 feet. The rear of the building has three small single-story, shed-roof additions that serve ancillary functions for the commercial space. Each storefront is capped with a sheet metal secondary cornice. The corner storefront exhibits minor distinction in detail from the other two storefronts.

## Match decision

Chosen GERS `d74688e4-c1a5-4ee5-aefb-a7c1ee5932be` v2, score 37.8, dist 2.2 m,
area 577 m², sources OpenStreetMap, Microsoft ML Buildings. score 37.8 dist 2.2m area 577m2 margin 8.7.
Anchor = footprint ring vertex-mean (-104.86031552727272, 39.37359545454546), never the NRHP point [-104.86040870999994, 39.373614116000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.1×22.1 m block on footprint axes
   (u at 89.9°, front at +v), flat roof per nomination/photo.
2. Openings/features: 8 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse; hotel storefronts, parapet.

Heights eave 7.7 m / total 8.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.6, 0.5, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 97000594 Keystone Hotel

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/2.5/2/3.5/3 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: three storefront bays, secondary cornices and parapet cap missing; small arched openings
footprintProblem: none
