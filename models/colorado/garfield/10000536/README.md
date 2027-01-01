---
nrhp_ref: 10000536
name: Wasson--McKay Place
state: colorado
county: garfield
city: Parachute
address: 259 Cardinal Way
gers_id: af2863a4-3a3e-4ad7-9647-aacbb55e84ce
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.0521534
lat: 39.449043724999996
eave_height_m: 3.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000536
sculpt: sculpt.py
anchor:
  lon: -108.0521534
  lat: 39.449043724999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000980a3bd656035bc0c666ecf07cb94340d31f50ec57035bc03251291b7bb943408ce953d856035bc06e13ee9579b94340fd8a901557035bc05747e92d79b94340b07db72f56035bc057a945e977b94340c8940f4155035bc0fd9fc37c79b9434039ee940e56035bc0268f029f7ab943407520eba955035bc02c7a4c497bb94340980a3bd656035bc0c666ecf07cb94340
  bbox:
  - -108.0522414
  - 39.4489719
  - -108.0520785
  - 39.4491254
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000536 — Wasson--McKay Place

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text-only (photos not digitized). No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized); Section 7 read where digitized, photo sheet viewed where digitized)

1024-0018 United States Department of the Interior National Park Service Section num ber 7 Page 1 DESCRIPTION The sandstone and ornamental concrete block Wasson-McKay house sits on what was originally the west side of Brennan Lane, in the Hurlburt Addition, number three, in the town of Parachute, Colorado. Directly behind the home is the original log icehouse/cabin and root cellar. Contributing Resources - Buildings House, 1902,1909 addition (Photos: 1-18) Local builder William Wilkinson built the one and one-half story Wasson-McKay House from locally quarried sandstone in 1902. In 1909 the owner had a one-story ornamental concrete block addition built at the southwest corner creating an “L" shaped plan. Both the original section and addition sit on a concrete foundation. A jerkinhead hipped roof with gabled dormers tops the 1902 section of the house.

## Match decision

Chosen GERS `af2863a4-3a3e-4ad7-9647-aacbb55e84ce` v4, score 90.0, dist 0.0 m,
area 113 m², sources Microsoft ML Buildings. score 90.0 dist 0.0m area 113m2 margin 65.1.
Anchor = footprint ring vertex-mean (-108.0521534, 39.449043724999996), never the NRHP point [-108.05212660099994, 39.44898052000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.1×12.4 m block on footprint axes
   (u at 47.4°, front at +v), hip roof per nomination/photo.
2. Openings/features: 2 front bays × 1 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney, dormers; .

Heights eave 3.6 m / total 6.3 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone walls [0.6, 0.53, 0.45, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 10000536 Wasson--McKay Place

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/2/2/3.5/4.5 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: L-plan jerkinhead hip with gabled dormers rendered as steep plain hip with only two arched openings
footprintProblem: none
