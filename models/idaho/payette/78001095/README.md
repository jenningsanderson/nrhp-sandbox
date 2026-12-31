---
nrhp_ref: '78001095'
name: Whitney, Grant, House
state: idaho
county: payette
city: Payette
address: 1015 7th Ave., N.
gers_id: e6be0223-debc-4fa7-affc-64c85eb4e2e2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.93116125
lat: 44.082176000000004
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001095
sculpt: sculpt.py
anchor:
  lon: -116.93116125
  lat: 44.082176000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e71c3c139a3b5dc092205c01850a46405e6743fe993b5dc0e6ae25e4830a4640dd0a6135963b5dc08d63247b840a46404e7e8b4e963b5dc039d55a98850a4640e71c3c139a3b5dc092205c01850a4640
  bbox:
  - -116.931279
  - 44.08215
  - -116.931043
  - 44.082202
footprint_problem: too-small
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001095 — Whitney, Grant, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mansard-roof brick residence with dormers and unbalanced Queen Anne massing; rectangular east two-story bay enhances verticality, round west tower with second-story balcony adds picturesqueness; heavily bracketed porch with hexagonal columns, original balustrade/cast-iron cresting missing; first-story windows stone segmental arches/sills, second-story flat arches, tower windows round-arched; bay window west side; third-floor ballroom intact. Photos viewed: west side from northwest (mansard dormers, west bay, round tower with open balcony) and front from southeast (porch columns, east bay, tower behind).

## Match decision

Chosen e6be0223 v1, score 90, point-in-footprint, but only 70.1 m2 as an 18.9x5.7 m sliver — a roof fragment. Adjacent candidates 0e1126ac (67 m2, 6 m north) and 2a4990b7 (54.5 m2, 15.1 m north) are further strips of the same large house, not separate defensible footprints. House modelled at documented scale (15x13 m) centred offset +3.5 m north of the sliver vertex-mean; footprint_problem fragmented, anchor unverified, confidence low-medium.
Anchor = footprint ring vertex-mean (-116.93116125, 44.082176000000004), never the NRHP point
(-116.93117547599996, 44.08218739400007). Match confidence: low-medium (fragmented footprint).

## Model / stages / palette / heights

1. Massing: 15x13 m two-story brick block offset north of fragment anchor, mansard roof, east rectangular two-story bay, round west tower with conical roof/balcony, south porch.
2. Openings: segmental-arch first-story sash, flat-arch second-story, round-arch tower windows, dormers in mansard, front door under porch.
3. Refinement: porch hexagonal columns/brackets, tower balcony rail, stone band/sills, chimney.

Heights eave 7.6 m / total 11.4 m: Two stories + mansard ballroom eave 7.6m/total 11.4m, tower cone to 12.6m in geometry, from photos.
Wall [0.52, 0.3, 0.23, 1], roof [0.36, 0.32, 0.3, 1], accent [0.86, 0.82, 0.74, 1], texture brick.
Gaps: footprint fragmented into roof strips; exact plan from photos/text only. Mapillary not used.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. true mansard frustum with shallow upper cap (not hip slab), dormers seated in mansard slopes, east rectangular bay with mansard cap and arch/sash windows, round west tower with balcony platform/posts/rail and cone, bracketed porch seated on deck; fragmented cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

Mansard dormers enlarged (1.95x2.25 m, arched) on all four slopes including rear; rear north windows/door, east windows, bracketed eave all round and west one-storey bay added so rear elevations are no longer blank. Fragmented footprint cap unchanged. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3/3/2.5/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: Mansard roof reads as a hip slab with tiny dormers and the east two-story bay is weak, though the round west tower/porch are present; chosen footprint is a 70 m2 roof fragment, capping fit.
footprintProblem: fragmented

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: Chosen footprint is a 70 m2 roof fragment, capping footprint fit; mansard dormers are tiny slits and rear elevations are blank versus the bracketed, bayed Queen Anne massing in the photos.
footprintProblem: fragmented
Regression: No regression vs stage-3: mansard, round tower with balcony, porch and east bay clearer; dormers remain underscaled.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/4/3.5/3.5/2 = 3.30
Verdict: HELD
Largest discrepancy: Chosen footprint is a 70 m2 roof fragment, capping footprint fit; mansard still reads broad/hip-like and the bracketed porch/east bay are simplified versus the Queen Anne photos, though enlarged arched dormers now appear on all slopes.
footprintProblem: fragmented
Regression: No regression vs stage-5: dormers enlarged, rear/east/west openings and bay added so no elevation is blank; round tower with balcony and porch retained.
