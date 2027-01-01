---
nrhp_ref: 08000710
name: First Baptist Church of Moffat
state: colorado
county: saguache
city: Moffat
address: 401 Lincoln Ave.
gers_id: 57856bc9-8a9d-4c14-8ada-67a7313002fa
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.9057135
lat: 37.998378887499996
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000710
sculpt: sculpt.py
anchor:
  lon: -105.9057135
  lat: 37.998378887499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b67a9807fa795ac07b922a40caff4240e5d022dbf9795ac06aebf18cc7ff424024b9fc87f4795ac0947e0c67c8ff424053b0c6d9f4795ac091c88855cdff4240ff1e61bdf6795ac07f2f8507cdff424094c72eacf6795ac0b57691f8cbff42401059a489f7795ac04a0856d5cbff4240b1225976f7795ac0bcdddca9caff4240b67a9807fa795ac07b922a40caff4240
  bbox:
  - -105.9058856
  - 37.9982773
  - -105.90555
  - 37.9984538
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 1.5
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000710 — First Baptist Church of Moffat

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; T-plan approximated cross-gable. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Generally T-shaped, concrete foundation ornamental concrete block walls wood sash/doors/trim; cross-gabled roof corner steeple + two secondary steeples + brick chimney; gables/spires/roofs stamped metal fishscale; panel-faced block chamfered smooth; double-hung stained-glass upper over clear lower, concrete sills/lintels; east concrete stair 7 risers to corner entry in projecting steeple, stained transom double five-panel doors, louvered upper steeple stamped metal; south three closely spaced 1/1 + Palladian gable window; west infilled openings + pair gable sash; interior sanctuary 1100sqft.

## Match decision

Chosen GERS `57856bc9-8a9d-4c14-8ada-67a7313002fa` v1, score 63.3, dist 1.7 m,
area 359.5 m², sources OpenStreetMap. score63.3 dist1.7m area360m2 name-sim1.00, 28.7x16.7m T-plan bounding, margin48.9.
Anchor = footprint ring vertex-mean (-105.9057135, 37.998378887499996), never the NRHP point
(-105.90564824099994, 37.99827982800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0×14.0 m block on footprint axes (u at 6°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 5.4 m / total 8.8 m from nomination form and photo proportion.
Wall [0.74, 0.7, 0.64, 1] roof [0.46, 0.48, 0.5, 1] accent [0.88, 0.85, 0.78, 1] texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 08000710 First Baptist Church of Moffat (saguache, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2.5/1.5/2.5/3.5/3 = 2.60
Verdict: HELD
Largest discrepancy: Corner steeple plus two secondary steeples are present but oversized with garbled intersecting roofs, and stained-glass/Palladian/south three-window rhythm is almost absent.
footprintProblem: none

T-plan approximated cross-gable; footprint named, bounding larger than model. Concrete-block/metal fishscale palette plausible.
