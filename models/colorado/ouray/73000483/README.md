---
nrhp_ref: '73000483'
name: Beaumont Hotel
state: colorado
county: ouray
city: Ouray
address: US 550
gers_id: 61aa4f16-5735-4364-80f3-c40f0e846499
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.67116465833334
lat: 38.02187876666667
eave_height_m: 10.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000483
sculpt: sculpt.py
anchor:
  lon: -107.67116465833334
  lat: 38.02187876666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008bd5308df0ea5ac050696913cc0243403365f1aceeea5ac080ed050bcc02434003ca4ba3eeea5ac0ad174339d1024340466f021df7ea5ac00044b060d102434064cdc820f7ea5ac0901e752acf024340dbe9bde7f6ea5ac0fb5e9e29cf0243405867c6ecf6ea5ac0affbd86ecc024340220c4d23f7ea5ac044bbaf6fcc0243400aca7e27f7ea5ac0ecd74235ca02434047ba55c6f5ea5ac045db8c2eca0243407c5aeac5f5ea5ac00a7b246fca024340ded38b90f0ea5ac02dc7d056ca0243408bd5308df0ea5ac050696913cc024340
  bbox:
  - -107.6713351
  - 38.0217951
  - -107.6708153
  - 38.0220147
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000483 — Beaumont Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint larger than historic block, mansard approximated as steep hip. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Imposing three-story brick-and-wood painted hotel; west front + south side corner facades, stone string course between first/second floors; plain entablature, mansard roof tiled/slated; double-hung windows, main floor colored-glass transoms, entrances with porches supporting balconies above; third-story segmental dormers; main corner tower + two minor towers (north end west facade, east end south facade) hipped roofs, pilasters, main tower vane; photo 1 viewed confirms corner tower/mansard/balconies.

## Match decision

Chosen GERS `61aa4f16-5735-4364-80f3-c40f0e846499` v2, score 56.6, dist 5.2 m,
area 1000.8 m², sources OpenStreetMap, Microsoft ML Buildings. score56.6 dist5.2m area1001m2 name-sim0.88 Beaumont Hotel & Spa, margin39.9; footprint 45.4x24.2m includes later/rear mass, model main block inside it.
Anchor = footprint ring vertex-mean (-107.67116465833334, 38.02187876666667), never the NRHP point
(-107.67122922999994, 38.02175112100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.0×22.0 m block on footprint axes (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 10.5 m / total 13.2 m from nomination form and photo proportion.
Wall [0.78, 0.72, 0.62, 1] roof [0.28, 0.27, 0.3, 1] accent [0.92, 0.9, 0.85, 1] texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 73000483 Beaumont Hotel (ouray, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2.5/2.5/2.5/3.5/2 = 2.60
Verdict: HELD
Largest discrepancy: Mansard roof rendered as a plain steep hip, corner/main towers are small plain pyramids, and balconies/porches, entablature and dense double-hung bays of the photo are missing/sparse.
footprintProblem: merged

Footprint 1001m2 includes rear/later mass (too-big/merged); model block inside it. Cream painted palette plausible. Fix mansard+dormers, towers, balcony/porch fronts.
