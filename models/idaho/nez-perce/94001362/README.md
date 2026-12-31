---
nrhp_ref: '94001362'
name: Wyatt, W. R. and Louisa E., House
state: idaho
county: nez-perce
city: Lewiston
address: 1524 Eighteenth Ave.
gers_id: f330ecb7-2e68-4f89-9ca3-4eabb8375766
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.00978115
lat: 46.401744925
eave_height_m: 6.3
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001362
sculpt: sculpt.py
anchor:
  lon: -117.00978115
  lat: 46.401744925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d88aec399f405dc0680586ac6e33474013b46e28a1405dc0d978b0c56e3347402b244f48a1405dc04dd070146a334740f0facc599f405dc0701c1dfc69334740d88aec399f405dc0680586ac6e334740
  bbox:
  - -117.0098439
  - 46.4016719
  - -117.0097184
  - 46.401818
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 94001362 — Wyatt, W. R. and Louisa E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Two-story frame clapboard, side-gable roof with broad lower-ridge gable center front (north), cornice returns, patterned shingles in gables, one-story rear ell ridge perpendicular, stone foundation, wood shingle roof, 1/1 sash, tripartite + fixed window north, fixed round-head windows east/west gable ends, wrap-around porch across front and NE corner with Doric columns. Photo: front gable two upper windows, porch below.

## Match decision

Chosen f330ecb7 v4 score90 point-in-footprint area143m2. Rejected e9682bc3 neighbor 14m.
Anchor = footprint ring vertex-mean (-117.009781150, 46.401744925), never the NRHP point
(-117.00983536199999, 46.40174124100008). Overture 2026-12-16.0, GERS f330ecb7-2e68-4f89-9ca3-4eabb8375766 v4,
score 90.0, dist 0.0m, area 143.4m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 9.1x15.8 m frame u at 0° (see sculpt.py), roof/tower massing per nomination. Front north +v; main block north, rear ell south demoted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.3 m / total 9.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.85, 0.81, 0.71, 1], roof [0.42, 0.36, 0.3, 1], accent [0.93, 0.9, 0.84, 1], texture clapboard.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); round-head gable windows reseated at the east/west gable apexes inside the roof slope (were floating beside the house); broader central front gable with patterned-shingle band, tripartite north window, porch fascia and s.cyl columns. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: none — point-in-footprint, area 143m2

## Judge reviews

# Independent judge — 94001362

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/2/2/4/5 = 3.20
Verdict: HELD
Largest discrepancy: Detached round-head gable window floats in air beside the house; broad central front gable does not read.
footprintProblem: none — point-in-footprint, area 143m2

Side-gable, rear ell and wrap porch present, but floating opening and weak front-gable/tripartite rhythm cap openings/features.

## Independent re-judge (stage-5)

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Light patterned-shingle triangles poke through the front roof slope and side elevations are sparse below the gables.
footprintProblem: none
