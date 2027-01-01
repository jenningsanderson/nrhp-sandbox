---
nrhp_ref: '96000978'
name: Rock Island Depot
state: oklahoma
county: tillman
city: Grandfield
address: 201 S. Bridge Rd.
gers_id: 7a078555-c6f6-4187-9b77-19217791e245
overture_version: 1
status: finished
held_reason: null
lon: -98.67923281
lat: 34.23074847
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000978.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000978.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000978
sculpt: sculpt.py
anchor:
  lon: -98.67923281
  lat: 34.23074847
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000277e310079ab58c0a764ef7b8a1d4140d34b8c657aab58c0b9a1ce818a1d4140274ae7687aab58c067672cf5871d4140211d1ec278ab58c0c06a76ee871d41404b9ccbc378ab58c0038e4ea7861d4140b256a30d76ab58c009933d9d861d414041fa810676ab58c0181a99918b1d4140fefe83fe78ab58c0a7d4809c8b1d4140277e310079ab58c0a764ef7b8a1d4140
  bbox:
  - -98.6793463
  - 34.2306706
  - -98.6790787
  - 34.2308231
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000978 — Rock Island Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

TEXT-ONLY (Photos PDF not digitized): 1920 Tudor Revival depot, deep-red weatherboard white stringcourse/surrounds, steep cross-gabled asphalt roof wide eaves exposed rafters, stucco half-timbered gable ends, central south gabled projection + small gabled porch square columns, 6/6 windows, panelled doors, concrete foundation. Section 7 read in full.

## Match decision

Chosen GERS `7a078555-c6f6-4187-9b77-19217791e245` v1, score 115.0, dist 0.0 m,
area 339.9 m², sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Rock Island Depot'"]. named point-in score115; margin 95.1 over next candidate score 19.9.
Anchor = footprint ring vertex-mean (-98.67923281, 34.23074847), never the NRHP point [-98.67916683399994, 34.23081286000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.5×18.0 m block on footprint axes (u at 174.5°, front at +v, centre offset -2.02,-0.44), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.

Heights eave 4.6 m / total 8.2 m from story count, nomination dimensions and
photo proportion. Palette wall [0.42, 0.13, 0.11, 1], roof [0.28, 0.26, 0.25, 1], accent [0.9, 0.88, 0.82, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 96000978 Rock Island Depot
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4.5 = 3.60
Verdict: PASS
Largest discrepancy: TEXT-ONLY (Photos PDF not digitized): stucco half-timbered gable ends, white stringcourse/surrounds and 6/6 rhythm are thin against deep-red weatherboard palette.
footprintProblem: none
Critique: Named point-in footprint (115); steep cross-gabled roof, wide eaves, central south gabled projection and small porch on square columns match Section 7 description.
Regression/detail check: Openings regular; cross-gable silhouette correct, no spurious dormers/spire/signage.
