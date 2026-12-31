---
nrhp_ref: '84000263'
name: St. Georges Presbyterian Church
state: delaware
county: new_castle
city: St. Georges
address: Main St.
gers_id: 277d3173-e441-42e3-886f-5d183a1947a9
overture_version: 2
status: finished
lon: -75.6519107625
lat: 39.555715875
eave_height_m: 6.2
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000263
anchor:
  lon: -75.6519107625
  lat: 39.555715875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000605ad427b9e952c09de568441fc743401e6b4606b9e952c0fcbf8f0f1fc743406e179aebb4e952c0d52df13625c7434079a576d0b6e952c0f76d2d3828c74340d0decfdfbae952c054b7692222c743405f9c5324bae952c084cb74f920c743405938a4acbae952c0a831c62c20c74340367c66a4b9e952c0f60258891ec74340605ad427b9e952c09de568441fc74340
  bbox:
  - -75.6520309
  - 39.5556194
  - -75.6516675
  - 39.5559149
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000263 — St. Georges Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1844 brick one-story temple-form Greek Revival, frame steeple; main 43'6 wide x 77'8 long, rear brick wing as wide x 25'2, frame lean-to 25 x 9'8; facade low pediment, four pilasters, plain entablature, central door, granite steps; five 3'9 x ~13 ft windows each side; wing door+two windows each side, four rear windows; steeple base, square louvered belfry, six-sided spire (Photos 1-2). Manse (separate candidate) not modelled.

## Match decision

Top candidate exact name, dist 1.0 m, score 89. Footprint length includes main+wing+lean-to; width slightly over 13.3 m documented (lean-to offset). Chosen GERS 277d3173-e441-42e3-886f-5d183a1947a9 v2, score 89.0,
dist 1.0 m, area 453.7 m2, Overture name "St. Georges Presbyterian Church",
height 5.028995037078857, evidence ['dist 1.0m', "name-sim 1.00 'St. Georges Presbyterian Church'", 'road-name in building name']. NRHP point [-75.65193966199996, 39.55581050600006]
(never the anchor). Anchor = footprint ring vertex-mean (-75.6519107625, 39.555715875), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands and
   documented features; lettering/relief not modelled.

Heights: eave 6.2 m, total 19.0 m. Main eave 6.2/ridge 9.0 m, steeple spire 19.0 m from Photos 1-2 proportions; nomination gives plan 43'6x77'8 main + 25'2 rear wing, windows ~13 ft tall. Overture height 5.03 m below ridge, not total.
Uncertainties: Steeple height from photo proportion; lean-to offset side inferred from Photo 2; roof covering colour not stated.

## Judge reviews

# Judge — 84000263 St. Georges Presbyterian Church (separate critical judge NJ25, did not sculpt)

Final scores: 3.5/3.5/3.0/4.0/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Steeple spire is too squat and wide (5 m cone overhanging the belfry) versus the tall, slender six-sided spire in Photos 1-2.
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Materials judged on sculpt WALL palette/texture (renderer ignores wall texture and shows beige).

Justification: Massing/roof: main temple block, lower rear wing and lean-to in correct sequence and documented lengths, though roof pitch reads steep. Openings/bays: five tall side windows, wing windows/door and central facade door regular and correct; facade door should be pale, not dark accent. Features: steeple base, louvered belfry, pilasters, entablature band and steps present, but spire proportions and dubious chimneys weaken identity. Materials/color: brick wall palette/texture with pale trim steeple is right (render beige is the texture-ignoring renderer, judged on palette); dark roof plausible, colour undocumented. Footprint fit: exact-name footprint, length includes main+wing+lean-to, width only slightly over documented 13.3 m.

Identity: Correct building; exact Overture name at 1.0 m, manse correctly excluded.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
