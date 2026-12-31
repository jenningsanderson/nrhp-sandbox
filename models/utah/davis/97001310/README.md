---
nrhp_ref: 97001310
name: Brandon, Thomas and Margaret, House
state: utah
county: davis
city: Centerville
address: 185 E. Center St.
gers_id: b56b90d1-c7ac-4832-8c3f-3c8098a61e0e
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.87691406
lat: 40.91831116
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001310
anchor:
  lon: -111.87691406
  lat: 40.91831116
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003d36b86320f85bc02b2f9ee6897544401464bac61df85bc08a65e9f9897544400f5fcbd01df85bc00b0a83328d7544403731c96d20f85bc041930e208d7544403d36b86320f85bc02b2f9ee689754440
  bbox:
  - -111.8769793
  - 40.9182709
  - -111.8768174
  - 40.9183715
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a5a0d174-ead3-44f1-926d-b5f5e9aab7d3
  judge_agent: 1e01949f-196c-41a8-972c-32d35df16751
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001310 — Brandon, Thomas and Margaret, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1881 hall-parlor remade c.1913 Bungalow: one-story stucco, low hip roof wide overhanging/flared eaves, exposed rafter ends, full-width porch/veranda south wrapping east, Tuscan columns, low railing, central shed dormer, gablets at ridge ends, picture windows with transoms flanked paired double-hung, leaded glass, rear frame shed addition. Photo p.1 viewed (south porch + hip roof + dormer).

## Match decision

Score 39.3, 0.7 m, 146 m2, margin 17.2; accepted. Chosen GERS b56b90d1-c7ac-4832-8c3f-3c8098a61e0e, score 39.3, dist 0.7 m,
area 145.9 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.87691406, 40.91831116), never the NRHP
point [-111.87681781199996, 40.918377322000026]. Duplicate-GERS check within tranche UT-15 and vs
first-half Davis UT-11: chosen GERS used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stucco wall texture with wall baseColorFactor,
   dark-glass accent openings, trim/foundation bands, open porch where documented.

Heights: eave 3.4 m, total 5.6 m. Eave 3.4/total 5.6 m from Section 7 stories + photo proportions; Overture height 4.1285014152526855.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Independent judge — 97001310 (Utah UT-15, Davis County)

Judge did not sculpt this model. Evidence: cache-ut15 nomination Text/Photos
(p.1 thumb; 97001324 photos not digitized), README evidence/match, candidate.gltf
rendered az0/az90/az180 (pipeline/render_gltf_png.py projection + rotated azimuths),
palette checked in glTF materials (wall/roof/trim/accent only; single wall color,
dark-gray roof, cream trim, dark glass — multi-material/shingle/stucco phases
therefore capped in materials score). Window triangular shards in the painter
renderer are a render artifact, not counted; invented dense side-elevation
openings are counted.

Identity/match: Score 39.3 accepted.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Flared eaves/rafter ends, gablets and picture-window transoms simplified
footprintProblem: none
Fix instructions: Add eave flare/rafter tails, ridge gablets, transom divisions

Regression/detail check: candidate.gltf is byte-identical to rounds/stage-3.gltf;
stages 1-3 only, no prior judge round to regress from. Detail pass vs Section
7/photo silhouette (porches, dormers, chimneys, gables, signature features)
is reflected in features score above; no complexity-without-evidence beyond
dense regular side windows noted where applicable. Pass bar mean>=3.5, no
category <3, footprint>=3; identity-held models stay HELD unless proven.
