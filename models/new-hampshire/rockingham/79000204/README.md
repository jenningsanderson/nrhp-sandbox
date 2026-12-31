---
nrhp_ref: 79000204
name: First Universalist Church
state: new-hampshire
county: rockingham
city: Kingston
address: Main St.
gers_id: d4bc45b6-351d-45ef-a2de-dcc465169b41
overture_version: 4
status: finished
held_reason: null
lon: -71.05407
lat: 42.9335279
eave_height_m: 5.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000204
sculpt: sculpt.py
anchor:
  lon: -71.05407
  lat: 42.9335279
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b390251873c351c0ebb8d04b7b7745403ceaf9e472c351c09bf573547f774540463e54bf77c351c04db450d77f774540b19586d077c351c0efdf617f7e77454034d6fece76c351c0bf2db3637e7745404025f8f076c351c00285d5b37b774540b390251873c351c0ebb8d04b7b774540
  bbox:
  - -71.0541879
  - 42.9334502
  - -71.0538876
  - 42.9335889
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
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

# 79000204 — First Universalist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Stick Style clapboard church facing west; rectangular nave, high pitched roof, two triangular dormers each side, 4 north / 5 south rectangular stencilled windows, NW-corner 4-level steeple (double windows, quatrefoil, double louvered belfry openings, clock faces, tapering spire), central double doors, raised porch across front under bracketed sloped roof, triple balcony windows, semicircular gable facing, chancel inset both sides with lower roof and round east window, brick foundation.

## Match decision

Chosen d4bc45b6 score32.6 dist7.4m area281m2, nearest by margin; footprint notch/tower projection at NW and 19.2x13.7m nave converge with Main St church form. Below 34 threshold: assumptive, identity_held. Rejected e5c35925 (19.9m, 136m2 house-size east) and 0c4279cc (26.2m south building).
Anchor = footprint ring vertex-mean (-71.0540700, 42.9335279), never the NRHP point
(-71.05379664299994, 42.93356424600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower on footprint axes (u at -4°).
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Refinement: bands/cornices, chimneys, porches/columns, steps as documented;
   lettering not modelled.

Heights eave 5.5 m / total 17.5 m from nomination form, documented
dimensions and photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 79000204 First Universalist Church
Judge agent: 891d1276-8edf-4126-ae13-c0c7e7f6ea33 (separate judge)
Final scores: 3/4/4/3/4 = 3.8
Verdict: PASS
Largest discrepancy: Steeple cap is a stubby pyramid over the clock stage; rebuild as tall tapering spire with peaked clock-face rooflets per Section 7/photos
footprintProblem: none
Section 7/photos: Stick Style clapboard nave, high pitched roof with two triangular dormers per side, 4 north/5 south windows, NW four-level steeple, raised front porch, inset chancel with round east window.
Openings match counts well: 5 south/4 north tall windows, triple balcony windows, double tower windows, quatrefoils, double arched belfry openings, clock discs and round chancel window.
Dormers read as small gabled spikes rather than triangular dormers, semicircular front gable facing is missing, and grey accent foundation does not read as brick.
Assumptive match scrutinised: 7.4m distance, NW tower notch and 19.2x13.7m nave converge with the church form; rejected neighbours are house-size/south buildings, so identity is plausible.
