---
nrhp_ref: 82000625
name: Watson Academy
state: new-hampshire
county: rockingham
city: Epping
address: Academy St.
gers_id: bda3987f-8c27-4cc9-92fe-36dea0124ce7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.07518647894737
lat: 43.0434203
eave_height_m: 6.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000625
sculpt: sculpt.py
anchor:
  lon: -71.07518647894737
  lat: 43.0434203
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000009a61fe65d2c451c0f87eb4498f85454059e839d8d1c451c011e15f048d8545407d93a641d1c451c07c7dad4b8d854540d67fe728d1c451c0ffa380fe8c8545409b98e436d0c451c023a875768d854540964eda0ad0c451c0c4e7f3f68c8545403d7c3e6fcfc451c0b20639398d854540600d068dcfc451c07c07e4b78d85454078978bf8cec451c01123df008e854540c690f705cfc451c06a824d428e854540b456b439cec451c0e7898cb38e8545401af1aec4cdc451c0582bc9f08e854540f6d21401cec451c0ec2c1fee8f854540f65c4b6dcec451c0634914b58f8545405bc6979acec451c0ecb6555a90854540c6d5123ccfc451c0995cd60e90854540605221c3cfc451c0cdc5843d92854540e28629dbd1c451c07480bb4791854540dcf70379d1c451c0104bb9b18f8545409a61fe65d2c451c0f87eb4498f854540
  bbox:
  - -71.0753417
  - 43.0433644
  - -71.0750591
  - 43.0435254
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000625 — Watson Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge; identity confident. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1883 2.5-story five-by-two-bay wooden academy, south gable-front principal block flanked by recessed one-story east/west wings with false gables under sweeping gable roof, central double-door entrance six-light transom, open porch hipped roof + pedimented gable, double turned columns/arched spandrel/balustrade, paired 4/4 sash, tripartite centre windows, ornate Stick/Queen Anne gable strapwork + bull's-eye windows, granite/brick foundation with flared drip cap; chimneys/tower removed. Photo 1 viewed (boarded).

## Match decision

Chosen bda3987f v2 score140.0 dist0.0 point-in-footprint area231.9 name 'Watson Academy' - confident.
Anchor = footprint ring vertex-mean (-71.0751865, 43.0434203), never the NRHP point
(-71.07520006799996, 43.04339447000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at 17.3°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 6.8m/total 11.8m steep gable-front from photo; Overture height 6.06m near eave, corroborating. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Sweeping unified gable roof rebuilt: main roof slopes continue down over both recessed one-story wings, replacing separate low wing gables; false-gable panels on wing fronts carry the bull's-eye windows (removed from main roof slopes); gable strapwork rebuilt as applied battens on the gable face with central bull's-eye; porch given double columns, spandrel band, brackets and side balustrades. Judge 2/3/2/3/4=2.8 HELD.

## Judge reviews

# Judge review — 82000625 Watson Academy
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Rebuild the sweeping unified gable roof over the recessed one-story wings with false gables, instead of separate low wing gables.
footprintProblem: none
Principal gable-front block, porch, tripartite centre window and bull's-eyes are attempted, and footprint identity is confident (named, point-in-footprint).
Wings have separate low gable roofs, contradicting the sweeping roof unifying recessed wings in text and Photo 1; rear roof plane is oversized.
Gable strapwork is a floating panel and bull's-eyes sit on roof slopes rather than wing triangular panels.
Porch lacks arched spandrel/balustrade detail; white clapboard/dark roof are broadly right.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Steep main roof/rear plane still dominates; gable strapwork is sparse battens, porch spandrel is a solid band not an arch
footprintProblem: none
Improvement vs prior 2.8: sweeping unified roof now continues over both recessed wings, false-gable panels carry bull's-eyes (off the roof slopes), strapwork applied to gable face, porch double columns/brackets/balustrades added.
Principal block, tripartite centre window and wing windows regular; no regression vs stage 3.
Confident footprint; held on roof mass and feature finesse, just below bar.
