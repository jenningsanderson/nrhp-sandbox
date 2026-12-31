---
nrhp_ref: '94001452'
name: Sherwood, Joseph, House and Store
state: idaho
county: fremont
city: Island Park
address: ID 87 W of jct. with US 20
gers_id: b2d05eb9-4300-4db1-9672-64227e440ad2
overture_version: 3
status: finished
held_reason: null
lon: -111.386359
lat: 44.6658945
eave_height_m: 6.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001452
sculpt: sculpt.py
anchor:
  lon: -111.386359
  lat: 44.6658945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001155f833bcd85bc0cfbef2203d554640d670917bbad85bc0d15ad1e638554640e36c3a02b8d85bc04757e9ee3a5546401e51a1bab9d85bc045bb0a293f5546401155f833bcd85bc0cfbef2203d554640
  bbox:
  - -111.386487
  - 44.665799
  - -111.386231
  - 44.66599
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 94001452 — Sherwood, Joseph, House and Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Simple frame structure c.1899, gable roof corrugated iron, overall approx. 55 ft wide x 37 ft deep (16.8x11.3 m; nomination also states 46 ft high, treated as overstated vs photos), 2.5 stories, rock foundation, wood clapboards; porch across front and sides with stairs at each end, side porches enclosed/enlarged; all windows 2-over-2 double-hung; south front double doors to store/post office, two windows right and one left, enclosed east side porch set back with single door; second floor four front windows; east/west gable ends two second-floor windows and one attic window; north rear shed-roof and cross-gabled storage additions, west shed addition collapsed. Photos viewed from southeast, southwest and northeast: weathered clapboard, steep metal roof, wraparound porch roof.

## Match decision

Chosen b2d05eb9 v3, score 90, point-in-footprint, 227.4 m2 rotated rectangle 16.5x13.7 m — 55 ft documented width, depth including enclosed porches. Frame u at -60 degrees along the front (southwest-facing) long side so orientation is not mirrored vs photo captions. Rejected unnamed blocks 380-446 m south.
Anchor = footprint ring vertex-mean (-111.386359, 44.6658945), never the NRHP point
(-111.38628593099997, 44.66588932800005). Match confidence: high.

## Model / stages / palette / heights

1. Massing: 16.5x13.7 m 2.5-story clapboard block in rotated frame, steep gable ridge along u, wraparound porch roof front/sides, rear shed + cross-gable additions demoted.
2. Openings: south double doors, 2/2 sash pattern per text (front 3+door ground, 4 second floor; gable ends 2+attic), rear two second-floor windows.
3. Refinement: porch posts, stairs at porch ends, stone foundation band, chimney.

Heights eave 6.4 m / total 11.2 m: 2.5 stories eave 6.4m/ridge 11.2m from photos; nomination 46ft (14m) height appears overstated for 11.3m depth and is not used. Overture height 3.3m is fragmentary.
Wall [0.48, 0.4, 0.32, 1], roof [0.42, 0.38, 0.34, 1], accent [0.8, 0.75, 0.66, 1], texture wood.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Main roof reads steeper/taller than the corrugated-iron roof in photos; wraparound porch, 2-over-2 pattern, gable-end windows and rear additions otherwise match and orientation is not mirrored.
footprintProblem: none
