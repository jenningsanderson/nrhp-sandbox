---
nrhp_ref: '88001529'
name: Cascade Boy Scout Camp
state: colorado
county: san-juan
city: Durango
address: Adjacent to Lime Creek Rd., San Juan National Forest
gers_id: 5f490e45-e26e-4cc9-a195-16dd7a867ce5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.80000251666667
lat: 37.65685585
eave_height_m: 5.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001529
sculpt: sculpt.py
anchor:
  lon: -107.80000251666667
  lat: 37.65685585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002bc313d536f35ac00380be8811d44240f2cddb7d33f35ac004e21a4410d442401cc6ee4c32f35ac0408a3a730fd44240058a58c430f35ac0c03c091115d442403bb7bf6930f35ac0dc91fb6717d44240201b92a435f35ac02f14556419d442402bc313d536f35ac00380be8811d44240
  bbox:
  - -107.8002217
  - 37.6567215
  - -107.7998299
  - 37.6570249
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001529 — Cascade Boy Scout Camp

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint oversize/hexagonal, cross plan inset. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence

Two-story log lodge symmetrical cross, each wing about 25x25ft, about 25ft high; pitched gable roofs, wood shingles overlain composition, reddish-brown roofing NW section; stone/mortar foundation skirt; each side of each wing two bays side-by-side four-paned windows with wood awnings; covered porch double-door entrance east wing, peeled pole/limb porch/railings plank stair/floor; chimneys kitchen/fireplace; gable-end paired windows later, knotty pine gable siding.

## Match decision

Chosen GERS `5f490e45-e26e-4cc9-a195-16dd7a867ce5` v1, score 40.3, dist 12.6 m,
area 765.2 m², sources OpenStreetMap. score40.3 dist12.6m area765m2 named Cascade Lodge name-sim0.51, margin40.3; footprint hexagon oversize vs cross plan, model cross inside.
Anchor = footprint ring vertex-mean (-107.80000251666667, 37.65685585), never the NRHP point
(-107.79987700099997, 37.656621865000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.0×23.0 m block on footprint axes (u at -13°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (see sculpt.py stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/tower/steps as documented (stage 3); lettering not modelled.

Heights eave 5.6 m / total 7.6 m from nomination form and photo proportion.
Wall [0.45, 0.33, 0.22, 1] roof [0.4, 0.26, 0.18, 1] accent [0.85, 0.8, 0.7, 1] texture log.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Independent judge — 88001529 Cascade Boy Scout Camp (san-juan, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Symmetrical cross plan and porch present, but intersecting roof planes overshoot/garble and two-bay-per-wing-side window rhythm with awnings is sparse.
footprintProblem: too-big

Footprint 765m2 hexagonal oversize vs cross plan (25ft wings); model inset. Log/reddish-brown palette plausible. Fix roof intersections and openings.
