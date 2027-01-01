---
nrhp_ref: 86000186
name: US Post Office--Rifle Main
state: colorado
county: garfield
city: Rifle
address: Railroad Ave. and Fourth St.
gers_id: 6463da10-57e9-479c-abfc-414ff36ed9e3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.7843805
lat: 39.5327445
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000186
sculpt: sculpt.py
anchor:
  lon: -107.7843805
  lat: 39.5327445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000056ef703b34f25ac00c2252d32ec443400aa0185932f25ac00c2252d32ec443400aa0185932f25ac0aa7d3a1e33c4434056ef703b34f25ac0aa7d3a1e33c4434056ef703b34f25ac00c2252d32ec44340
  bbox:
  - -107.784438
  - 39.532679
  - -107.784323
  - 39.53281
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000186 — US Post Office--Rifle Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; arched windows, chimneys. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

TOWN STATE DESCRIPTION CONDITION CHECK ONE CHECK ONE X-EXCELLENT _DETERIORATED X_UNALTERED X_ORIGINALSITE —GOOD _RUINS —ALTERED —MOVED _FAIR _UNEXPOSED HATF DESCRIBETHE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE The Rifle Main Post Office is a square brick building with classically inspired Colonial Revival detailing. It has a hipped slate roof, and retains much of its original interior detailing in the public lobby. Rifle contains a number of late-19th and early-20th century red brick sandstone structures. A topographic survey dated 3/22/39 showed the following structures on the site: two one-story frame houses; one two-story frame house; and miscellaneous frame sheds, garages, and coal houses. These include: interior molding brick dentils along the entrance vestibule and the cornice; and entrance with leaded glass adjacent to the door, wooden fluted columns, a band above the front door with thirteen stars, a large cast eagle fronting the transom, and brass and copper lanterns flanking the front steps.

## Match decision

Chosen GERS `6463da10-57e9-479c-abfc-414ff36ed9e3` v2, score 34.3, dist 5.7 m,
area 144 m², sources OpenStreetMap, Microsoft ML Buildings. score 34.3 dist 5.7m area 144m2 margin 9.1.
Anchor = footprint ring vertex-mean (-107.7843805, 39.5327445), never the NRHP point [-107.78441249499997, 39.53262797200006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.9×14.5 m block on footprint axes
   (u at 0.0°, front at +v), hip roof per nomination/photo.
2. Openings/features: 3 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands; arched windows, chimneys.

Heights eave 3.6 m / total 6.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.5, 0.28, 0.2, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 86000186 US Post Office--Rifle Main

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/2.5/2/3/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: Colonial Revival entrance with columns/eagle, paired chimneys and arched window rhythm missing
footprintProblem: none
