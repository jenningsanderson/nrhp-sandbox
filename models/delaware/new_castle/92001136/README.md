---
nrhp_ref: '92001136'
name: Thomas, David W., House
state: delaware
county: new_castle
city: Odessa
address: 326 Thomas Landing Rd., Appoquinimink Hundred
gers_id: b15cb091-be19-4744-9e05-d8cf38c99da9
overture_version: 2
status: finished
lon: -75.62709934444445
lat: 39.445887
eave_height_m: 6.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001136
anchor:
  lon: -75.62709934444445
  lat: 39.445887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009458086124e852c049545ee113b9434076cc2f3924e852c05003610212b943409bf0017022e852c01ad6f95c12b943403cbab65c22e852c0a449737511b94340adbd4f5521e852c0b0af75a911b9434001d3b36a21e852c056eeaaac12b943408a2f247120e852c0a31529de12b94340e97c789620e852c06db477a114b943409458086124e852c049545ee113b94340
  bbox:
  - -75.6272204
  - 39.4458453
  - -75.6269801
  - 39.4459421
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001136 — Thomas, David W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Built about 1820, 'two-story, three-bay, gable-roofed brick building with an interior brick chimney pile in either gable end. A contemporary kitchen wing abuts the eastern gable end. A twentieth-century laundry room was added against the eastern wall of the kitchen wing'; 32' x 19' hall-parlor, walls clad in modern aluminum siding with ornamental shutters over Flemish/common bond, north front 3-bay with central door, rear 3 sash each floor, two attic windows in each gable; two-story kitchen wing ~2 ft lower (2 sash front ground, 1 above; rear door+window), one-story laundry wing with south door (Sec.7 + cont. p.2). Photo p.1 looking southwest: white siding, dark shutters, stepped-down east wings, tall kitchen chimney. Icehouse contributing but separate, not modelled.

## Match decision

Top candidate name 'David W. Thomas House', score 50.6, dist 5.6 m, 143.5 m2. Frame u=7.3deg: main u-9.87..-0.42 x v-1.52..4.85 (9.45x6.37 m vs text 9.75x5.79 m), kitchen u-0.42..5.03 extending rearward to v-4.6, laundry u5.03..10.19 x v-1.16..4.85; front (north, +v) flush. Identity confident. Chosen GERS b15cb091-be19-4744-9e05-d8cf38c99da9 v2,
score 50.6, dist 5.6 m, area 143.5 m2,
Overture name 'David W. Thomas House', height 3.936786413192749, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 5.6m', "name-sim 0.65 'David W. Thomas House'"]. NRHP point [-75.62697160399995, 39.445837727000026] (never the anchor).
Anchor = footprint ring vertex-mean (-75.62709934444445, 39.445887), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands and
   documented features; lettering not modelled.

Heights: eave 6.0 m, total 9.3 m. Main eave 6.0 m, ridge 8.4 m, chimney tops 9.3 m; kitchen eave 5.4 m (~2 ft lower per text), laundry eave 2.9 m, from Photo p.1. Overture height 3.94 m not used.
Uncertainties: Kitchen footprint depth (9.45 m) exceeds photo proportions; modelled with shallow pitch to keep ridge below main. Address in text is 440 Thomas Landing Rd vs match record 326; match-record address kept in front matter.

## Judge reviews

# Judge NJ31 — 92001136 David W. Thomas House (separate critical judge, did not sculpt)
Final scores: 3.5/4.0/3.5/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Kitchen wing footprint depth (9.45 m rearward) makes that wing far deeper than the stepped east wings in Photo p.1, even with a shallow roof pitch.
footprintProblem: too-big
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Massing 3.5 — two-story three-bay main, slightly lower two-story kitchen wing and one-story laundry wing step down eastward as documented; kitchen depth above. Openings 4.0 — symmetrical three-bay north front, rear three-sash rhythm, kitchen two-ground/one-above front and laundry south door; centre upper shutters missing. Features 3.5 — three chimneys, dark ornamental shutters, entry hood/steps and cornice present. Materials 4.0 — white clapboard/aluminum-siding palette, dark shutters and composition roof match photo. Footprint 3.0 — main 9.45x6.37 m close to 32x19 ft and front flush, but kitchen outline oversize rearward. Regularity/silhouette: bays regular, stepped silhouette correct.
Identity: Confident — Overture name 'David W. Thomas House', 5.6 m, stepped-wing form matches nomination/photo.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
