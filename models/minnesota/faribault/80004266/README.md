---
nrhp_ref: '80004266'
name: First National Bank
state: minnesota
county: faribault
city: Winnebago
address: Main St. and Cleveland Ave.
gers_id: 8dfe47a6-0ce8-4257-a418-36f120f72c5c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 1.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.16618035
lat: 43.76753141
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004266
sculpt: sculpt.py
anchor:
  lon: -94.16618035
  lat: 43.76753141
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000004e846808a28a57c0e30d7a8038e245403026a204a28a57c0a915a6ef35e24540deebff779f8a57c0799109f835e245401fc484879f8a57c0eb27525040e2454079ded7929f8a57c0eb27525040e245408b1bb7989f8a57c04261ab5f44e24540d6027b4ca48a57c060a8685144e245404d648b49a48a57c097db076a42e24540e7e099d0a48a57c06d5c5a6842e245405221c3cfa48a57c05b9544f641e245405efd8e97a48a57c0f0541bf741e245406a1e7695a48a57c050bfb0a140e2454029bcba19a48a57c07a3e5ea340e24540b85f9912a48a57c0f33ee99f3be24540dc0da2b5a28a57c0dcfc1aa43be245402af004b1a28a57c0b98ecc7e38e245404e846808a28a57c0e30d7a8038e24540
  bbox:
  - -94.1663095
  - 43.767271
  - -94.1659832
  - 43.7677116
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 1.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 1.0
  - 1.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 1.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004266 — First National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-storey rectangular Carthage-marble Classic Revival bank, flat roof rudimentary cornice simple gabled parapet main facade, symmetrical facades flat pilasters, tall windows bas-relief+metal leaf panels, recessed entry flat portico scrolled brackets flanked by 2 columns, stone water table, drive-in rear, former security building incorporated south. Photo west viewed: FIRST NATIONAL BANK frieze, tall central window.

## Match decision

Chosen GERS `8dfe47a6-0ce8-4257-a418-36f120f72c5c` v4, score 90.0, dist 0.0 m,
area 957.3 m², sources Microsoft ML Buildings. score90 point-in-footprint area957m2 merged bank+security bldg+drive-in; bank block modelled at front portion, lower annex behind/side, footprintProblem merged flagged in report.
Anchor = footprint ring vertex-mean (-94.16618035, 43.76753141), never the NRHP point [-94.16598485099996, 43.76732458500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.8×48.8 m frame (u at 1°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 7.6 m / total 8.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004266 (mn20j, independent judge, not sculptor)

Scores: 2/1/1/3/1 = 1.60
Verdict: HELD
Largest discrepancy: merged 957m2 footprint renders as two flat slabs with no legible marble bank facade
footprintProblem: one-of-several

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Carthage-marble palette/flat roof/gabled parapet are nominal, but symmetrical pilasters, tall windows with bas-relief/metal panels, recessed entry portico with scrolled brackets/columns, water table and FIRST NATIONAL BANK frieze do not read; security building/drive-in annex dominates.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
