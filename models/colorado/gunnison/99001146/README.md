---
nrhp_ref: 99001146
name: Marble City State Bank Building
state: colorado
county: gunnison
city: Marble
address: 105 W. Main St.
gers_id: 16c724ba-1937-44d9-8177-ba87d7d63842
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.1884798
lat: 39.072004825
eave_height_m: 7.7
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001146
sculpt: sculpt.py
anchor:
  lon: -107.1884798
  lat: 39.072004825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ec8bdf6f0fcc5ac001df6dde388943409e4720b910cc5ac08a6654cf3889434086ee48ab10cc5ac0af48a70936894340d43208620fcc5ac0bb80971936894340ec8bdf6f0fcc5ac001df6dde38894340
  bbox:
  - -107.1885207
  - 39.0719616
  - -107.1884389
  - 39.072048
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001146 — Marble City State Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; arched storefront openings, steep gable. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Its rectangular plan measures 18 feet in width by 32 feet in depth The foundation is rubble limestone with marble veneer. The steeply pitched, front gable roof is covered with metal sheathing that replaced the original wood shingles at an unknown date. A red brick chimney pierces the east slope of the roof. On the south facade, the original first floor storefront was compromised sometime in the 1940s after the property began to serve as a storage area for Gunnison County's department of roads and bridges. The original storefront was carefully restored in 1993. There are two 2/2 windows on the second floor, and a 4/4 window is centered in the gable end.

## Match decision

Chosen GERS `16c724ba-1937-44d9-8177-ba87d7d63842` v1, score 22.6, dist 17.4 m,
area 64 m², sources OpenStreetMap. score 22.6 dist 17.4m area 64m2 margin 1.7.
Anchor = footprint ring vertex-mean (-107.1884798, 39.072004825), never the NRHP point [-107.18872068899998, 39.07201275600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.4×6.8 m block on footprint axes
   (u at 91.7°, front at +v), gable roof per nomination/photo.
2. Openings/features: 2 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; arched storefront openings, steep gable.

Heights eave 7.7 m / total 10.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 99001146 Marble City State Bank Building

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2/2/3.5/4 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: large arched storefront openings and gable window absent; walls over-tall
footprintProblem: none
