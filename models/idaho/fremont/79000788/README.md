---
nrhp_ref: '79000788'
name: Sack, Johnny, Cabin
state: idaho
county: fremont
city: Big Springs
address: Island Park
gers_id: b844af57-59f2-44c4-a2de-1e2341c6cb33
overture_version: 1
status: finished
held_reason: null
lon: -111.25495105
lat: 44.50025345
eave_height_m: 3.1
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000788
sculpt: sculpt.py
anchor:
  lon: -111.25495105
  lat: 44.50025345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ddb5847c50d05bc05a6e1fa809404640ee9007c751d05bc0b47169a1094046407d34e6bf51d05bc0b50710f4064046406c59637550d05bc05c04c6fa06404640ddb5847c50d05bc05a6e1fa809404640
  bbox:
  - -111.2549913
  - 44.5002122
  - -111.2549108
  - 44.5002947
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 79000788 — Sack, Johnny, Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Exceptionally well-made log bungalow approx. 20x27 ft (6.1x8.2 m) with sleeping and entry porches; two second-story bedrooms via shed-dormer extension to the east; native stone piers/foundation of enclosed entry porch; varied wooden sash, mostly fixed, second-story end windows sliding; roof pitch, extended eaves, exposed rafters and chopped gables are bungalow features. Photos viewed: south (front) gable end with entry porch, glazed sleeping porch to the east (left in south view), white-painted log ends/chinking, stone porch piers; northeast corner showing long east side, shed dormer and rear deck.

## Match decision

Chosen b844af57 v1, score 55.5, dist 1.2 m, named 'Johnny Sack's Cabin', 56.5 m2, 6.4x9.1 m N-S rectangle matching 20x27 ft plus porches. Only candidate; no rejection needed.
Anchor = footprint ring vertex-mean (-111.25495105, 44.50025345), never the NRHP point
(-111.25499635699998, 44.500202330000036). Match confidence: high (exact name).

## Model / stages / palette / heights

1. Massing: 6.4x9.1 m log block, steep gable ridge N-S, enclosed glazed sleeping porch east, entry porch south, shed dormer on east slope.
2. Openings: south door + paired fixed windows, glazed porch bays east, small sash north/east/west, sliding attic end windows.
3. Refinement: stone entry piers, white corner log-end accent strips, exposed-rafter brackets under eaves, chimney.

Heights eave 3.1 m / total 6.1 m: 1.5-story bungalow eave 3.1m/total 6.1m from photo proportion over 6.4m width.
Wall [0.34, 0.2, 0.13, 1], roof [0.3, 0.28, 0.24, 1], accent [0.88, 0.84, 0.74, 1], texture log.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 4/3.5/3.5/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Shed-dormer and sleeping-porch glazing are oversized pale slabs without sash division; log massing, entry/sleeping porches, stone piers and white log-end accents otherwise match.
footprintProblem: none
