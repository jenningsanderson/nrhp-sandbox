---
nrhp_ref: '74001655'
name: Presbyterian Church
state: oklahoma
county: beaver
city: Beaver City
address: 3rd St. and Ave. E
gers_id: 2a894d2f-3689-44b0-84e4-ccba8ed568cd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 3.4, verdict HELD); ships with quality
  noted, iteration continues; awaiting judge; identity_held reassigned, Baptist annex
  candidate rejected
lon: -100.52041926
lat: 36.81427695
eave_height_m: 4.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001655
sculpt: sculpt.py
anchor:
  lon: -100.52041926
  lat: 36.81427695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000264344204d2159c0d581621a3c684240964eda0a502159c0c34483143c684240a16fc108502159c01835a9b23968424072929c024f2159c042b456b439684240a83231024f2159c02ae8514c39684240cc39c2b34e2159c0bfa7284d3968424096992db44e2159c089a8d3cb39684240ea831bdf4d2159c0b32781cd39684240b4e386df4d2159c09b6fe93d3a684240fcc3961e4d2159c0302fc03e3a684240264344204d2159c0d581621a3c684240
  bbox:
  - -100.5205104
  - 36.8142486
  - -100.520332
  - 36.8143342
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; below judge pass bar (mean 3.4, verdict HELD); ships with
    quality noted, iteration continues; awaiting judge; identity_held reassigned,
    Baptist annex candidate rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001655 — Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Frame Presbyterian church, sanctuary 24x40 ft, basement extended 24 ft west for classrooms, vestibule enlarged 8x14 ft, belfry peak 34 ft above sanctuary floor with original bell, original siding, stained-glass windows same size as original, brick chimney removed; photo: white clapboard gabled nave, 3 tall windows long side, open belfry with steep pyramidal spire at front end, external basement stair.

## Match decision

Chosen GERS `2a894d2f-3689-44b0-84e4-ccba8ed568cd` v2, score 20.7, dist 19.3 m,
area 121.2 m², sources OpenStreetMap, Microsoft ML Buildings.
nearest/top 400.7 m2 named 'First Baptist Church Annex Youth Center' 22x26 m rejected wrong name/size; chosen 121.2 m2 15.9x9.4 m dist 19.3 fits 24x40 ft sanctuary+west extension; identity_held reassigned.
Anchor = footprint ring vertex-mean (-100.52041926, 36.81427695), never the NRHP point
(-100.52070879399997, 36.81419180300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×7.4 m block (centre offset 0.0,1.6 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/towers/steps as documented; lettering not modelled.
5. Judge fix (stage 5): Stage 5 fix: modelled to documented length - 12.2 m sanctuary plus lower 7.3 m west basement/classroom extension with external stair (west end overruns the too-small footprint, flagged); eaves raised; total height corrected to 10.4 m belfry peak (34 ft).

Heights eave 4.4 m / total 10.4 m (belfry peak) from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 74001655 Presbyterian Church
Independent judge (separate from sculptor, tranche ok1-2). Evidence: cache-ok1-2 nomination Text Section 7 + Photos; candidate.gltf rendered with pipeline/render_gltf_png.py (painter-sort occlusion discounted where sculpt.py coding was checked).
Scores: 3/4/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: modelled length is too short for the 24x40 ft sanctuary plus 24 ft west basement/classroom extension, and stated total height 6.2 m understates the modelled/documented ~10.4 m belfry peak.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): White clapboard gabled nave, three tall stained-glass windows on the long side, front vestibule/door and open belfry with bell and steep pyramidal spire match the photo silhouette well. Basement/external stair and west extension are not clearly expressed, eaves read low, and the footprint was reassigned after rejecting the named Baptist annex, so identity/footprint fit remain held.
Regression/detail check: Gothic windows regular, spire correct and original bell present; no chimney (correctly removed), no dormers/signage.
