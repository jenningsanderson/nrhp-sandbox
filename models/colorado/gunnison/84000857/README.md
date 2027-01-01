---
nrhp_ref: 84000857
name: Webster Building
state: colorado
county: gunnison
city: Gunnison
address: 229 N. Main St.
gers_id: 4004deb1-cf91-45fc-a888-45f9d787fdff
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.9273396
lat: 38.545915083333334
eave_height_m: 9.9
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000857
sculpt: sculpt.py
anchor:
  lon: -106.9273396
  lat: 38.545915083333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fc81bc6859bb5ac0238d6555df45434069e8fa9955bb5ac0e1cbe957df454340220b879455bb5ac0a41d92b5e1454340b30ea2105cbb5ac0c89750c1e145434089d40f455cbb5ac01591bccee1454340f51439445cbb5ac0644ee152df454340fc81bc6859bb5ac0238d6555df454340
  bbox:
  - -106.9275067
  - 38.5458778
  - -106.9270984
  - 38.5459536
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000857 — Webster Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; commercial block cornice. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Being three stories tall, the structure is a dominant ediface along Gunnison T s Main Street. It is abutted on the north by a single story commercial building and on the south by a low, two-story structure. Since the low horizontal form of these adjacent buildings extends to both ends of the block, the three story verticality of the Webster Building looms like a tower in the block*s center. It is constructed of red brick, probably locally made,l laid in a stretcher bond pattern^ on a foundation of coursed native sandstone and rubble. On the north, west, and south walls the brick is unadorned and broken with minimal, apparently utilitarian bays. The sides of the building are unremarkable, originally having been painted in bold black and white lettering, "Dry Goods & Carpets." There were originally two chimney pots on each side opening upon a flat roof.

## Match decision

Chosen GERS `4004deb1-cf91-45fc-a888-45f9d787fdff` v1, score 90.0, dist 0.0 m,
area 289 m², sources OpenStreetMap. score 90.0 dist 0.0m area 289m2 margin 52.4.
Anchor = footprint ring vertex-mean (-106.9273396, 38.545915083333334), never the NRHP point [-106.92719702799997, 38.545899948000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.0×8.3 m block on footprint axes
   (u at 0.1°, front at +v), flat roof, tower per nomination/photo.
2. Openings/features: 9 front bays × 3 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; commercial block cornice.

Heights eave 9.9 m / total 14.1 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick walls [0.5, 0.3, 0.22, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 84000857 Webster Building

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/2.5/3.5 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: flat roof rendered as massive dark parapet mass; bracketed cornice, signage and red brick missing
footprintProblem: none
