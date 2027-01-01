---
nrhp_ref: 90001502
name: Pike's Peak Grange No. 163
state: colorado
county: douglas
city: Franktown
address: 3093 CO 83
gers_id: 136a6e52-3922-429f-8b6c-115674be1efd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.7606282
lat: 39.407191069999996
eave_height_m: 3.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001502
sculpt: sculpt.py
anchor:
  lon: -104.7606282
  lat: 39.407191069999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000088cad0c2af305ac097fa1e9a1eb44340a6811fd5b0305ac0afe0c84d1eb443402991e975b0305ac069f8bb1c1bb44340e43be75dab305ac092431f871cb4434096ccb1bcab305ac019eda7b51fb44340017d6cdcac305ac0491520651fb443401ff23bf2ac305ac05b385a1f20b44340301576acad305ac04fd257eb1fb44340832adac1ad305ac03776e4a320b443402ff598edaf305ac03dc38a0920b4434088cad0c2af305ac097fa1e9a1eb44340
  bbox:
  - -104.760793
  - 39.4070774
  - -104.7604594
  - 39.4072461
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001502 — Pike's Peak Grange No. 163

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; long grange hall. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

Other; Vernacular Wood Frame - Front Gable________ foundations Stone walls _______Wood ___________ roof _______Asphalt other _____ ____ _____ Describe present and historic physical appearance. Built primarily by Grange members who donated their labor, the hall was dedicated on 5 March 1909 and is a nice example of the front gabled Vernacular Wood Frame type and rectangular shaped building typically constructed in rural Colorado from the 1860s. (See Photos 1, 2, 3, and Floor Plan 1.) The grange hall, with its single-story 26-by-60-by-12-feet rectangular shape sheathed in fir clapboard, painted white, rests on a foundation of rhyolite stone and concrete. Its original entry door at the west end was reached by climbing five wooden stairs onto a small porch through the single door to the 24-by-8-feet anteroom. Two nine-feet high, transomed doors open into the meeting hall. Twelve, original double-hung sash windows measuring 7-by-2-feet are found on the west, north, and south walls.

## Match decision

Chosen GERS `136a6e52-3922-429f-8b6c-115674be1efd` v2, score 20.2, dist 220.5 m,
area 365 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT nearest unnamed footprints; chosen candidate named "Pikes Peak Grange" (name-sim 0.81) 365m2 long hall fits photo, NRHP point offset 220m.
Anchor = footprint ring vertex-mean (-104.7606282, 39.407191069999996), never the NRHP point [-104.76218536399995, 39.40886714900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.0×14.6 m block on footprint axes
   (u at 10.1°, front at +v), gable roof per nomination/photo.
2. Openings/features: 7 front bays × 1 stories, rect openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, porch, chimney; long grange hall.

Heights eave 3.6 m / total 8.6 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood walls [0.9, 0.88, 0.82, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 90001502 Pike's Peak Grange No. 163

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3/2.5/2.5/4/2.5 = 2.90 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: 26x60ft white front-gable hall modelled on 365m2 footprint with sparse windows
footprintProblem: too-big
