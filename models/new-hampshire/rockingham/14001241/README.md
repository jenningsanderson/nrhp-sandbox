---
nrhp_ref: 14001241
name: New Castle Congregational Church
state: new-hampshire
county: rockingham
city: New Castle
address: 65 Main St.
gers_id: 9dfd7b87-e3ec-4a9e-a185-ba27ac2a8ca5
overture_version: 3
status: held
lon: -70.7164745211
lat: 43.0711537421
eave_height_m: 7.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001241
sculpt: sculpt.py
anchor:
  lon: -70.7164745211
  lat: 43.0711537421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001400000089d40f45dcad51c05787927f1c8945405f80d82dddad51c0bcf0deac1c894540590520a4ddad51c08ff4b3a217894540eec792dedcad51c0d0871d7c178945409654b7c4dbad51c07123c044178945402ae67ba1dbad51c08e6445c318894540f51a71b7daad51c0943b2295188945404f1ebbb0daad51c0ffd76fdc18894540143df031d8ad51c05f56725f188945401585a7a1d7ad51c0614381881e8945405cbe3fefd7ad51c0d9bb9a971e894540df4037ead7ad51c079e173cc1e8945402b7986bad9ad51c043b40c271f89454049d74cbed9ad51c008ca6dfb1e8945409c48d51bdaad51c0d240e20d1f8945407841446adaad51c0ceeb3eb61b894540bf77407edbad51c09890c5ec1b894540c57c2f74dbad51c02ddad2591c894540bf74a444dcad51c015c616821c89454089d40f45dcad51c05787927f1c894540
  bbox:
  - -70.7166529
  - 43.0710226
  - -70.7162861
  - 43.0712632
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001241 — New Castle Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1828-36 Federal/Greek Revival white clapboard church, fieldstone/granite foundation, gable asphalt roof, north 3-bay shallow pavilion flat parapet, 3 six-panel doors with transoms, tall round-top 12/12 sash above, granite steps, square platform + irregular-octagon belfry arched openings balustrade bell, rounded octagonal cap finial ball weathervane; east 2 rows x4 12/8 sash dark-green blinds, south 2 round-top 16/12 + exterior brick chimney + flat-roof furnace addition, west mirrored east with passage to parish hall. Photos in Text PDF viewed: white church, red-brown belfry dome, parish hall wing.

## Match decision

confident: top score114.6 dist0.0 area471.7 point-in-footprint; footprint is church+connected parish hall complex, church modelled in east/north block u1.4..14.2 v-9.4..12.5, parish hall lower west block; identity_held=false. Chosen GERS `9dfd7b87-e3ec-4a9e-a185-ba27ac2a8ca5` v3, score 114.6, dist 0.0 m,
area 471.7 m². Anchor = footprint ring vertex-mean (-70.7164745, 43.0711537),
never the NRHP point (-70.71638899999994, 43.07111100000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -6°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

5. Fix: parish hall shrunk inside the complex footprint and windowed on three sides with door; solid octagonal belfry replaced by open belfry (8 corner posts, arched openings on 4 faces, dark bell core, balustrade all sides); side windows corrected arched->rectangular 12/8 sash with dark-green blinds; foundation/chimney recoloured granite/brick-dark, not blind-green.

Heights eave 7.5 m / total 15.0 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 14001241 New Castle Congregational Church
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Parish-hall block oversize/blank and belfry is solid octagon with no arched openings; shrink hall, open belfry with balustrade.
footprintProblem: complex
Gable church with north pavilion, 3 doors, tall round-top windows above and octagonal belfry cap present.
Side elevations use arched windows in two rows where evidence is rectangular 12/8 sash with blinds - detail regression.
White clapboard/dark roof correct, but dark-green blind accent misapplied to chimney and foundation band.
Footprint 471.7 m2 is church+parish hall complex; modelled plan exceeds it and hall dominates.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Belfry core/arches read dark-green and cap is a cone, not the rounded red-brown octagonal dome; parish hall still bulky.
footprintProblem: complex
Improvement vs prior 3.00: hall is shrunk/windowed, belfry has posts/openings/balustrade, and side windows are corrected to rectangular sash with green blinds; foundation/chimney no longer green.
Regression check vs stage 3: window regularity restored, but green bell core is a new colour defect and furnace addition remains absent.
