---
nrhp_ref: 1835718
name: Phillips County Courthouse
state: colorado
county: phillips
city: Holyoke
address: 221 Interocean Ave.
gers_id: 07122744-1bb0-4806-b38f-82c5ef9e2e87
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.30140697777777
lat: 40.58409142222222
eave_height_m: 10.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001306
sculpt: sculpt.py
anchor:
  lon: -102.30140697777777
  lat: 40.58409142222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e6ecf88a499359c05fcda6c8c64a44400e0176244d9359c065d295bec64a44407325a71b4d9359c0fd0ba947bf4a4440ecf1e780499359c0f706ba51bf4a4440ab306c83499359c062f9f36dc14a4440f29ab22e499359c0f6b8ca6ec14a4440db58e432499359c0127e4ee6c44a444028ae7488499359c07dbe77e5c44a4440e6ecf88a499359c05fcda6c8c64a4440
  bbox:
  - -102.3015834
  - 40.5839624
  - -102.3013417
  - 40.5841914
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001306 — Phillips County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

Flat-roof 2.5-story+basement courthouse buff brick terra-cotta center taller partial 3rd story, stringcourses, 5 center 2nd windows transoms, grooved curvilinear entrance piers 7 steps, blue foliated terra-cotta cornice tiles. Photos not digitized.

## Match decision

Chosen GERS `07122744-1bb0-4806-b38f-82c5ef9e2e87` v2, candidate #0, score 114.5, dist 0.0 m,
area 491.4 m², name Philips County Courthouse, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.98 'Philips County Courthouse'"].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.30140697777777, 40.58409142222222), never the NRHP point [-102.30154226399998, 40.58397410300006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.8×20.9 m block on footprint axes (u at 88.5°,
   front at +v), flat roof, eave 10.4 m / total 11.6 m.
2. Openings/features: 5 front bays, 2 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.8, 0.68, 0.5, 1] roof [0.45, 0.42, 0.4, 1],
   texture brick/terra-cotta. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 07001306 Phillips County Courthouse

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3.5, features 2.5, materials/color 3, footprint fit 4.5 (mean 3.30)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: taller partial 3rd-story center, grooved curvilinear entrance piers and blue foliated terra-cotta cornice absent; uniform 2-story block
footprintProblem: none
