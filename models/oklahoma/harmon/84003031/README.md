---
nrhp_ref: '84003031'
name: Harmon County Courthouse
state: oklahoma
county: harmon
city: Hollis
address: W. Hollis St.
gers_id: 6afdcdd7-2f43-443c-a185-09fa52d1d450
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 3.2, verdict HELD); ships with quality
  noted, iteration continues; identity_held: named footprint south of chosen point-in
  footprint; awaiting judge'
lon: -99.91885122
lat: 34.68462695
eave_height_m: 15.0
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003031
sculpt: sculpt.py
anchor:
  lon: -99.91885122
  lat: 34.68462695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000adbb1ef1d0fa58c0c9b0e5f0a457414065deaaebd0fa58c0e40a94b99e5741404a3668f9cbfa58c0088552c59e5741405c7347ffcbfa58c0ed2aa4fca4574140adbb1ef1d0fa58c0c9b0e5f0a4574140
  bbox:
  - -99.9190028
  - 34.6845314
  - -99.9186996
  - 34.6847225
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; below judge pass bar (mean 3.2, verdict HELD); ships
    with quality noted, iteration continues; identity_held: named footprint south
    of chosen point-in footprint; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003031 — Harmon County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: identity_held: named footprint south of chosen point-in footprint; awaiting judge. No judge scores claimed.

## Evidence

1926 four-story polychrome brick Plains Commercial courthouse, limestone accents, stone cornice with low brick parapet, four brick pilasters separating tripartite window groupings, decorative stone insets/parquet brickwork between 2nd-3rd floors, cut-stone doorways with bracketed pediments, recessed double doors. Photo viewed: south front facing north, five-bay rhythm with tripartite center groups.

## Match decision

Chosen candidate 0 score 90 point-in-footprint area 579.4m2 28x21m, width fits photo facade proportion; flagged: candidate 1 south is OSM-named Harmon County Courthouse (474m2) - possible annex/duplicate, identity_held for judge/coordinator check. Chosen GERS `6afdcdd7-2f43-443c-a185-09fa52d1d450` v4, score 90.0, dist 0.0 m, area 579.4 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-99.91885122, 34.68462695), never the NRHP point (-99.91873469199999, 34.68462198200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 4/4/3/3/2 HELD, wrong-building?): added north pilasters and decorative stone insets/parquet panels between 2nd-3rd floors N+S. Identity conflict (point-in chosen vs OSM-named footprint south) NOT resolved by geometry — remains identity_held for coordinator/rematch; no footprint switch made without evidence.

Heights eave 15.0 m / total 16.2 m from story count and photo proportion. Palette wall [0.48, 0.3, 0.26, 1], roof [0.4, 0.38, 0.36, 1], accent [0.78, 0.72, 0.62, 1], texture brick. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84003031

Scores: 4/4/3/3/2 = 3.2
Verdict: HELD
Largest discrepancy: identity unresolved: OSM-named Harmon County Courthouse footprint lies south of chosen point-in footprint, so this may be wrong/annex building
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Model itself reads well vs south-front photo: four storeys, tripartite groups separated by pilasters, stone cornice/low parapet, pedimented entry. But footprint fit cannot pass until named-vs-chosen conflict is resolved by coordinator/rematch. Decorative stone insets/parquet brickwork between 2nd-3rd floors missing; pilasters south only. Regression/detail: windows regular tripartite, no invented spire/statue/chimneys.
