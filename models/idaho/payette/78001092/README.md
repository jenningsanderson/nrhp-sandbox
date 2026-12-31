---
nrhp_ref: '78001092'
name: Coughanour Apartment Block
state: idaho
county: payette
city: Payette
address: 700--718 1st Ave., N.
gers_id: 15a44418-3a2d-4dd3-a510-ad6a84a760a4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9354436
lat: 44.075631066666666
eave_height_m: 11.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001092
sculpt: sculpt.py
anchor:
  lon: -116.9354436
  lat: 44.075631066666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000729879bcda3b5dc0279c82a1b30946408571dccee33b5dc0dad028b8b30946402c6e92d5e33b5dc036d2ad32ae0946403fb1a94ee23b5dc04e147c2eae094640c84f9951e23b5dc07f5cd19cab094640bdf26acadf3b5dc0d85f1b96ab0946407c31efccdf3b5dc086538b2da9094640fb3669bfda3b5dc0cd19f620a9094640e9f989b9da3b5dc07765170cae0946407e5d3c72da3b5dc07765170cae09464061ff756eda3b5dc0762b9501b1094640c696d4bfda3b5dc00beb6b02b1094640729879bcda3b5dc0279c82a1b3094640
  bbox:
  - -116.9357809
  - 44.0754739
  - -116.935207
  - 44.0757971
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001092 — Coughanour Apartment Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story brick commercial-style apartment block; decorative motifs in brick with pressed-tin applied ornament and leaded-glass transoms; brick pilasters and cornice, first-story leaded-glass segmental arches capping windows; original 1902 building is the two-story section facing north, 1905 large west addition with corner entry, further section two years later; first story eight offices and a barroom, remainder apartments. Photo viewed from northwest: pale brick, chamfered corner bay with paired arched windows, regular tall sash upper floors, arched storefront openings ground floor, dentilled cornice/parapet with pedimented corner block.

## Match decision

Chosen 15a44418 v1, score 90, point-in-footprint, 1361.8 m2 L-shaped footprint. North block modelled 44.4x18.7 m three stories (centre offset north-west of vertex-mean), south-east wing in footprint modelled demoted at two stories. Rejected dfdc8f08 (1866.6 m2, 16.3 m south, merged) and 541e8f6d (1895 m2 east).
Anchor = footprint ring vertex-mean (-116.9354436, 44.075631066666666), never the NRHP point
(-116.93530439199998, 44.075617256000044). Match confidence: high.

## Model / stages / palette / heights

1. Massing: north three-story block + demoted south-east wing, flat parapet roofs, chamfered NE corner bay.
2. Openings: segmental-arch ground openings north/east, tall flat sash upper floors in pilaster bays, corner paired windows; south wing sparse.
3. Refinement: cornice/dentil bands, pilaster strips, corner pediment block, string courses.

Heights eave 11.2 m / total 12.4 m: Three stories eave 11.2m/parapet 12.4m from photo proportion.
Wall [0.72, 0.62, 0.52, 1], roof [0.34, 0.31, 0.28, 1], accent [0.86, 0.82, 0.74, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. stepped massing: 3-story east corner block + 2-story west wing, chamfered corner bay with paired arch windows and elevation-triangle corner pediment, pilasters/cornice, parapet/inset roofs, demoted south section; merged cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

Chamfer corner bay rebuilt proud of the rectangle corner (it was buried inside the full walls) with paired arched sash, corner door, seated pediment block and large pediment (apex 14.3 m) with inner triangle, disc and finial; rear south/west faces and demoted south section articulated with arched/sash windows and pilasters. Merged footprint cap unchanged. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3/3.5/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: Chamfered corner bay lacks its pedimented corner block and the stepped two-story original section is not distinguished from the three-story addition; merged L footprint's south-east wing is demoted, capping footprint fit.
footprintProblem: merged

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Chamfered corner bay's pedimented corner block is only a tiny triangle and the stepped blocks end in blank rear slabs; merged L footprint caps footprint fit at 3.
footprintProblem: merged
Regression: No regression vs stage-3: two-storey original section now stepped below the three-storey addition, arched ground-floor and tall upper openings legible.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/4/3.5/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Chamfered corner bay is now proud with paired arched sash and corner door, but its pedimented corner block still reads as a small cap rather than the photo's tall pedimented block, walls are taupe-brown versus pale brick, and the merged L footprint caps fit at 3.
footprintProblem: merged
Regression: No regression vs stage-5: corner bay, stepped two-/three-storey blocks and rear articulation improved; pediment scale and pale-brick colour remain the gaps.
