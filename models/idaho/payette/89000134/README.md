---
nrhp_ref: '89000134'
name: US Post Office--Payette Main
state: idaho
county: payette
city: Payette
address: 915 Center Ave.
gers_id: 54779b78-4aa4-4ab4-a64d-99686ff31894
overture_version: 2
status: finished
held_reason: null
lon: -116.93317520000001
lat: 44.07519725
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000134
sculpt: sculpt.py
anchor:
  lon: -116.93317520000001
  lat: 44.07519725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000030a589d2b93b5dc0a67ede54a4094640941fa79ebb3b5dc023fce659a4094640413855adbb3b5dc0465387269a09464044f174f8b53b5dc0109ce9149a094640b5368dedb53b5dc08acdc7b5a10946404e0350d6b93b5dc0ad4786c1a109464030a589d2b93b5dc0a67ede54a4094640
  bbox:
  - -116.9333299
  - 44.0750147
  - -116.932979
  - 44.0753281
footprint_problem: too-big
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 89000134 — US Post Office--Payette Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Single-story red brick building on raised concrete basement, original construction plus west addition (1964); original facade flat, symmetrical, five bays, centred entry bay with two window bays each side (all flat-arched); granite steps/landing flanked by square concrete buttresses capped with limestone to double-door entry; flanking window bays same size as entry, plain cast-limestone panels inset above sash (transport reliefs), end windows narrower with flat cast-concrete lintels/sills and plain panel above; addition slightly recessed, two window bays like original end windows; continuous plain band, plain brick parapet with cast-concrete coping, flat built-up tar roof behind. Photos 1-2 viewed: long south front, entry right of centre (addition west/left), limestone band, raised basement.

## Match decision

Chosen 54779b78 v2, score 90, point-in-footprint, named 'USPS', 793.0 m2 L-shaped footprint. Front block modelled 28.1x16.0 m inset at south portion (centre offset (+1.65,-12.0 m) from vertex-mean, containing NRHP point, entry offset east of centre per original+west-addition plan); rear/north-west remainder demoted low. Rejected f36aaac3 'Wells Fargo Bank - Payette Branch' (172.6 m) and unnamed neighbours.
Anchor = footprint ring vertex-mean (-116.93317520000001, 44.07519725), never the NRHP point
(-116.933181865, 44.07507582100004). Match confidence: high (named USPS; rear demoted).

## Model / stages / palette / heights

1. Massing: 28.1x16 m one-story brick block inset south, raised basement, flat roof behind brick parapet, demoted rear wing.
2. Openings: south facade original five bays east + two addition bays west, flat-arch sash, centred-original double door offset east, basement windows; side bays sparse.
3. Refinement: limestone band/coping, entry buttresses/steps, relief panels as blank accent boxes (no sculpted relief).

Heights eave 5.6 m / total 6.4 m: One story on raised basement eave 5.6m/parapet 6.4m from photos; Overture height 4.51m approx eave.
Wall [0.56, 0.32, 0.24, 1], roof [0.34, 0.31, 0.28, 1], accent [0.86, 0.82, 0.74, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Relief panels, entry buttresses and sash are simplified pale slabs and the rear merged remainder is a demoted slab, capping footprint fit; seven-bay south front with entry offset for the west addition matches.
footprintProblem: merged
