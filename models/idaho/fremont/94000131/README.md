---
nrhp_ref: '94000131'
name: Big Falls Inn
state: idaho
county: fremont
city: Island Park
address: W bank of Henrys Fork at Upper Mesa Falls in Targhee NF
gers_id: 0440a45c-0f6b-47a1-9898-39a465db04f1
overture_version: 1
status: finished
held_reason: null
lon: -111.32787880000001
lat: 44.187735575
eave_height_m: 4.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000131
sculpt: sculpt.py
anchor:
  lon: -111.32787880000001
  lat: 44.187735575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000ed4ced5fbd45bc0e99898d30a1846404e756d14fed45bc0838b70ee0a18464084431438fed45bc0dacfbde204184640327c9f05fcd45bc0d49cbcc80418464097a0d0fcfbd45bc0d99b734b06184640218dafe2f9d45bc068284932061846401555bfd2f9d45bc0d2d2cbde081846409d8eb6e0fbd45bc0ae861ff7081846400ed4ced5fbd45bc0e99898d30a184640
  bbox:
  - -111.3280163
  - 44.187646
  - -111.327748
  - 44.1878336
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 94000131 — Big Falls Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Large 1.5-story log inn on concrete foundation, truncated T plan: main section 62x30 ft (18.9x9.1 m), rear ell approx. 21x34 ft (6.4x10.4 m); three primary gables and large dormer gable over main (west) entrance, gable ends with fish-scale/diamond shingles; peeled round logs 6-9 in, saddle-notched, concrete chinking; west facade slightly outset centre ell, inset full-length front porch under balcony/dormer on massive log-segment columns, low log porch walls, balcony with newel posts/balusters; 2-over-1 sash and fixed single-lite windows, fenestration pattern unaltered; two stone fireplaces at ends of main room. Photos viewed looking southeast/northeast/east: steep light metal roofs, west dormer/balcony, arched porch openings.

## Match decision

Chosen 0440a45c v1, score 58.1, dist 6.9 m, named 'Big Falls Inn', 312.4 m2, T-shaped footprint 21.4x20.7 m matching main block (west, N-S) plus rear ell (east). Rejected decb9d2e/ff54e1ba/552483d0 tiny 10-12 m2 unnamed outbuildings 68-75 m west.
Anchor = footprint ring vertex-mean (-111.32787880000001, 44.187735575), never the NRHP point
(-111.32772444499994, 44.187830578000046). Match confidence: high (exact name, T plan).

## Model / stages / palette / heights

1. Massing: main log block 11.5x20.7 m (footprint-rooted, centre offset west of vertex-mean) steep gable ridge N-S; rear ell east 10.4x9.3 m gable ridge E-W; west dormer gable over balcony.
2. Openings: west entry + porch arches, balcony double doors, sash/fixed windows on gable ends and ell, sparse rear.
3. Refinement: log porch columns, balcony rail, stone end chimneys, shingle gable accent triangles via dormer cheeks.

Heights eave 4.2 m / total 9.6 m: 1.5-story steep-roof inn eave 4.2m/ridge 9.6m from photo proportion over 11.5m main width.
Wall [0.32, 0.2, 0.13, 1], roof [0.55, 0.52, 0.48, 1], accent [0.85, 0.8, 0.68, 1], texture log.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: West balcony/balustrade and arched inset porch are weak/thin-columned versus the massive log columns and balcony in photos; truncated-T log massing, steep roofs, dormer gable and end chimneys match.
footprintProblem: none
