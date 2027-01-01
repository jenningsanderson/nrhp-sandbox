---
nrhp_ref: 73000464
name: Alpine Hose Company No. 2
state: colorado
county: clear-creek
city: Georgetown
address: 507 5th St.
gers_id: 7cb14720-140b-4647-9cba-e1ef1251dedf
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.69686142500001
lat: 39.705424775
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000464
sculpt: sculpt.py
anchor:
  lon: -105.69686142500001
  lat: 39.705424775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065897379986c5ac0f0b9b8324dda4340348c71b4996c5ac09d45949b4dda4340bde2a9479a6c5ac09f0f858549da4340b83f170d996c5ac05ec4d21b49da434065897379986c5ac0f0b9b8324dda4340
  bbox:
  - -105.6969165
  - 39.7053561
  - -105.6968063
  - 39.7054934
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 1.5
  - 4.0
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

# 73000464 — Alpine Hose Company No. 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; hose tower with pyramidal cap. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

However, when the bell tower was added it was tied into the back of the first building. The front section is a two story rectangular structure with a false front topped by a plain cornice. On the first story of the facade (north side) there is along window on the left and a door on the right with double fire doors in the center. The second story front is marked by three long windows with individual lintels. The bottom floor was for storage of hose carts and equipment. The bell tower portion of the building was built on in 1880.

## Match decision

Chosen GERS `7cb14720-140b-4647-9cba-e1ef1251dedf` v3, score 17.3, dist 22.7 m,
area 93 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT merged 1631m2 top candidate (shared with Grace Episcopal); chosen candidate is named "Georgetown Firefighting Museum Alpine Hose No 2" 93m2.
Anchor = footprint ring vertex-mean (-105.69686142500001, 39.705424775), never the NRHP point [-105.69718113199997, 39.705361940000046].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.1×6.6 m block on footprint axes
   (u at 77.7°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 4 front bays × 2 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse; hose tower with pyramidal cap.

Heights eave 6.8 m / total 11.0 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.88, 0.85, 0.78, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 73000464 Alpine Hose Company No. 2

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/2.5/1.5/4/3.5 = 2.70 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: false front, double fire doors and tall bell tower missing from gable house block
footprintProblem: none
