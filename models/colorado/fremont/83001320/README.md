---
nrhp_ref: 83001320
name: Holy Cross Abbey
state: colorado
county: fremont
city: Canon City
address: US 50
gers_id: 8422a61f-090b-4569-9ab1-2eddc1cee265
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.20088173599999
lat: 38.448752508
eave_height_m: 9.9
total_height_m: 21.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001320
sculpt: sculpt.py
anchor:
  lon: -105.20088173599999
  lat: 38.448752508
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000d2ba57f7d94c5ac0c65d73fd7139434079fc2834da4c5ac042c417377f394340be9f1a2fdd4c5ac000d589157f3943406b5ca4f5dc4c5ac0663b95c272394340ca4a3899dd4c5ac096bf31ba72394340acec7195dd4c5ac0725f18fa71394340caeb7717de4c5ac0cc6262f371394340a06cca15de4c5ac0250a88a47139434017ceda12de4c5ac0c044172f713943409f776341e14c5ac0315c1d0071394340f863a428e14c5ac0ec5fa3f66c394340fa19283adc4c5ac0153b75406d3943402a9ec431dc4c5ac093ecc7dc6b394340608610a1db4c5ac0a529a7e26b394340e9dfe46ddb4c5ac0f82702e66b39434019648165db4c5ac0d6e7c5e468394340857f6cedd84c5ac07d128e0f6939434044ec0214d94c5ac07a9e89fa6e3943400e21f829d84c5ac0f116a3096f394340fdfdbd6fd74c5ac079e008f76f3943407a7bc674d74c5ac0618495af7039434080c5d0a0d74c5ac0855a78037139434074a4e9a2d74c5ac0139f967a71394340cd0358e4d74c5ac0556012787139434056a247e7d74c5ac07892191472394340d2ba57f7d94c5ac0c65d73fd71394340
  bbox:
  - -105.2012485
  - 38.4485136
  - -105.2006492
  - 38.4491948
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001320 — Holy Cross Abbey

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; abbey complex main block only, towers. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Description Condition X excellent good fair deteriorated ruins unexposed Check one unaltered X altered Check one _X original site moved date Describe the present and original (if known) physical appearance The Holy Cross Abbey (1924-1926) is a 3% story T-shaped building located about % mile east of Canon City, Colorado. Facing south, the building measures three hundred feet north-south by one hundred ten feet east-west. This can be seen in the bay window, the treatment of the triangular pediments on both sides of the building (Pictures 5 and 6) and the tall, fluted chimney (Picture 3 ). The result is an English feeling which is reinforced by the upper story gables and the Abbot's quarters immediately to the north of the chapel. (Picture 5) What seems, at first, to be the English half-timbered style is, in reality, nothing more than stucco .and. The focal point for the entire structure is the tower on the south end.

## Match decision

Chosen GERS `8422a61f-090b-4569-9ab1-2eddc1cee265` v2, score 102.8, dist 0.0 m,
area 1658 m², sources OpenStreetMap, Microsoft ML Buildings. score 102.8 dist 0.0m area 1658m2 margin 85.4.
Anchor = footprint ring vertex-mean (-105.20088173599999, 38.448752508), never the NRHP point [-105.20086100599997, 38.44875759000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.9×33.9 m block on footprint axes
   (u at 92.2°, front at +v), gable roof, tower per nomination/photo.
2. Openings/features: 9 front bays × 3 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; abbey complex main block only, towers.

Heights eave 9.9 m / total 21.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette stone/brick walls [0.65, 0.52, 0.4, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 83001320 Holy Cross Abbey

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2.5/3/2/3/2.5 = 2.60 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: T-shaped 300x110ft abbey with south tower and half-timber gables collapsed into plain gable with spire token
footprintProblem: wrong-shape
