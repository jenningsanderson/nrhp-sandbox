---
nrhp_ref: '89000136'
name: US Post Office--St. Anthony Main
state: idaho
county: fremont
city: St. Anthony
address: 48 W. First North
gers_id: aa4e4e3d-7797-4063-914c-f4bbee495667
overture_version: 3
status: finished
held_reason: null
lon: -111.68352597777778
lat: 43.96712048888889
eave_height_m: 5.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000136
sculpt: sculpt.py
anchor:
  lon: -111.68352597777778
  lat: 43.96712048888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000008049850cbfeb5bc06d1a80b2cefb454009e23c9cc0eb5bc07e575fb8cefb454003dd4da6c0eb5bc01615713ac9fb454027d0717fbfeb5bc02e573f36c9fb4540452e3883bfeb5bc03bdd1e29c7fb454039cbd188beeb5bc0e8dec325c7fb45401c6d0b85beeb5bc0c9491751c9fb454046c4ded5bceb5bc0224d614ac9fb4540162939ccbceb5bc09c9e1caacefb45408049850cbfeb5bc06d1a80b2cefb4540
  bbox:
  - -111.6836334
  - 43.967015
  - -111.6833983
  - 43.9672461
footprint_problem: too-big
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000136 — US Post Office--St. Anthony Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story brick post office on raised basement platform; north front five flat-arched bays (two window bays flanking centred entry), American-bond brick, limestone/wood detailing, concrete steps/granite landing, bronze lanterns, flat built-up tar roof; entry double doors with transom framed by fluted wooden pilasters supporting simple entablature; 8-over-12 double-hung sash with flat limestone sills/wide lintels and recessed brick panels below; limestone coping; east facade four identical window bays. Photos 1-3 viewed (front and both corners).

## Match decision

Chosen aa4e4e3d v3, score 102.7, point-in-footprint, named 'United States Post Office', 375.2 m2. Footprint is main block 18.8x18.4 m (centre offset north of vertex-mean) plus a narrow south loading appendage, modelled demoted/low. Rejected a9b29c74 'Frontier Credit Union' (18.4 m east) and other named neighbours.
Anchor = footprint ring vertex-mean (-111.68352597777778, 43.96712048888889), never the NRHP point
(-111.68341307699995, 43.96711060000007). Match confidence: high (exact name/function).

## Model / stages / palette / heights

1. Massing: 18.8x18.4 m one-story brick block on raised basement, flat roof behind limestone coping, low south loading wing demoted.
2. Openings: five flat-arch north bays (centred double door + transom, paired sash each side), four east bays, three west bays per photos, basement windows.
3. Refinement: pilasters/entablature, limestone band/coping, steps, lantern boxes, chimney.

Heights eave 5.4 m / total 6.1 m: One story on raised basement eave 5.4m/parapet 6.1m from photos; Overture height 4.73m close to eave.
Wall [0.58, 0.3, 0.22, 1], roof [0.35, 0.33, 0.3, 1], accent [0.86, 0.83, 0.76, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 4/3.5/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Five-bay front and flat roof match, but 8-over-12 sash, pilasters/entablature and lanterns are simplified to pale slabs; south loading appendage in the merged footprint is demoted, capping footprint fit.
footprintProblem: merged
