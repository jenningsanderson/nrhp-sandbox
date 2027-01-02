---
nrhp_ref: '72000966'
name: Grace Episcopal Church
state: north-carolina
county: jones
city: Trenton
address: Lake View Dr. and Weber St.
gers_id: db8438a0-c49c-4277-9ade-2c02c94e54a3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive <=25m score 25.3<34
lon: -77.35379715
lat: 35.06211435
eave_height_m: 4.3
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000966
sculpt: sculpt.py
anchor:
  lon: -77.35379715
  lat: 35.06211435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009bbf5312a35653c0c4f24295f58741404c05cbc7a45653c05822abb6f6874140e7954627a65653c0fce99a24f18741403550cf71a45653c067ba3203f08741409bbf5312a35653c0c4f24295f5874140
  bbox:
  - -77.3538912
  - 35.0620121
  - -77.3537031
  - 35.0622166
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive <=25m score 25.3<34
  sculptor_agent: 8fbb0c44-13e6-4248-b549-72bc8d9f96ff ncD2
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000966 — Grace Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Cache-shared NPS PDFs are not-digitized placeholders. Substitute: nomination building description via historic-structures.com extract (1885 Carpenter Gothic board-and-batten, low brick foundation, south gable central double door flanked by triangular diamond-paned stained glass, gable vent, three-bay sides, scalloped cornice/bargeboards, rear triangular window, three-stage square steeple with pyramidal shingle spire and wooden cross) and NC HPO Trenton Historic District text (https://files.nc.gov/historic-preservation/nr/JN0005.pdf). No photos viewed; colours inferred. Description: https://www.historic-structures.com/nc/trenton/grace-episcopal-church/

## Match decision

Chosen score 25.3, dist 14.7 m, area 209.1 m2 (10.2x20.3 m). Rejected runner-up 21.6, dist 18.4 m, area 307.2 m2 (13.3x23.0 m): Trenton district text places both Grace Episcopal Church and its parish house at the NW corner of Lakeview/Weber, and the nomination's 'small' three-bay church fits the 209 m2 candidate, not the larger dwelling-scale footprint. Assumptive nearest <=25 m match; identity flagged for judge.
Anchor = footprint ring vertex-mean (-77.35379715, 35.06211435), never the NRHP point
(-77.35357090499997, 35.062098685000024).

## Model / stages / palette / heights

1. Massing: 20.3x10.2 m nave (u at 68 deg NNE, south front -u), steep gable, brick foundation, three-stage steeple + pyramidal spire at south end.
2. Openings: front double door + flanking triangular stained glass + gable vent, three gothic windows per side, rear window, steeple louvers.
3. Refinement: scalloped cornice band, steeple cornices, wooden cross, steps.

Eave 4.3m, roof ridge 7.6m, steeple spire/cross top 11.9m inferred from small Carpenter Gothic church with three-stage steeple; Overture height 4.57m not used as total. Palette wall [0.93, 0.91, 0.85, 1], roof [0.36, 0.37, 0.38, 1], accent [0.55, 0.42, 0.2, 1]
(inferred where noted above). Gaps/inference flagged in held_reason and above; unseen
elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 72000966 Grace Episcopal Church

Scores: 3/4/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: identity vs the parish house at the same corner is unverified (score 25.3, 14.7m, no name) and a 20.3m-long nave is large for the documented 'small' three-bay church
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: rectangular nave, steep gable, low foundation and three-stage steeple with pyramidal spire/cross at south gable give the right silhouette; steeple base stage is a tall blank box astride the ridge. Openings: central double door flanked by triangular stained glass, gable vent, three gothic windows per side, rear window, steeple louvers - documented pattern complete and regular, though side bays are widely spaced over 20.3m. Features: scalloped cornice band, steeple cornices, cross present; scalloped bargeboards/corbel frieze simplified. Materials: board-and-batten with amber stained glass plausible, colours inferred. Footprint/identity: rejection of 307m2 candidate as parish house is reasoned but rests only on size; with both buildings at the same corner and no name/photo confirmation, identity cannot be passed - unsure-match.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
Nomination description extract + HPO district text; NPS placeholders, no photos viewed - text-only judging. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.
