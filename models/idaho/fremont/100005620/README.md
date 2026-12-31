---
nrhp_ref: '100005620'
name: Albaugh, Eleanor, Cabin
state: idaho
county: fremont
city: Island Park
address: 4141 Upper Teton Ave.
gers_id: 51618b49-d42a-43ab-a4c8-1c6e4095c7ff
overture_version: 3
status: finished
held_reason: null
lon: -111.327844
lat: 44.5012945
eave_height_m: 2.9
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005620
  idaho_shpo_nomination: https://history.idaho.gov/wp-content/uploads/Albaugh_Eleanor_Cabin_100005620.pdf
sculpt: sculpt.py
anchor:
  lon: -111.327844
  lat: 44.5012945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007a34d593f9d45bc0f1d8cf62294046407a34d593f9d45bc037514b732b404640d2e3f736fdd45bc037514b732b404640d2e3f736fdd45bc0f1d8cf62294046407a34d593f9d45bc0f1d8cf6229404640
  bbox:
  - -111.327955
  - 44.501263
  - -111.327733
  - 44.501326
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

# 100005620 — Albaugh, Eleanor, Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926 1.5-story vernacular log cabin (original east wing round logs, 1945-55 west addition D-logs nearly doubling size), side-gabled steep roof, standing-seam metal (green in photos), shallow open eaves/exposed rafter tails, two ridge chimneys left of centre, decorative pink-sandstone fireplace/chimney on south front flanked by three-part picture windows, small gabled entry porch right of centre with heavy pine door, green shutters with pine-tree motif; east and west gable ends each with gabled porch over door, casement windows and attic window. NPS PDFs are not-digitized placeholders; Idaho SHPO nomination PDF used as substitute (Section 7 read, exterior photos 1-8 viewed).

## Match decision

Chosen 51618b49 v3, score 90, point-in-footprint, 122.7 m2, 17.6x7.0 m E-W rectangle — the side-gabled cabin with front (south) to Upper Teton Ave. Rejected cf33217a (score 21.3, 18.7 m west, 173 m2 irregular — neighbour) and distant unnamed blocks.
Anchor = footprint ring vertex-mean (-111.327844, 44.5012945), never the NRHP point
(-111.32787799999994, 44.50129800000008). Match confidence: high.

## Model / stages / palette / heights

1. Massing: 17.6x7.0 m log block, steep side gable (ridge E-W), gabled porches south/east/west.
2. Openings: south picture windows flanking stone chimney, entry door right of centre, casements east, 1/1 sash west/rear, attic gable windows.
3. Refinement: sandstone front chimney breast, ridge chimneys, porch posts/rails, green shutters as accent boxes.

Heights eave 2.9 m / total 5.8 m: 1.5-story cabin, eave 2.9m/total 5.8m from photo proportion and footprint width; Overture height 3.69m is eave-ish and understates steep roof.
Wall [0.36, 0.24, 0.16, 1], roof [0.16, 0.32, 0.28, 1], accent [0.85, 0.8, 0.7, 1], texture log.
Gaps: exact porch widths from photos; NPS nomination not digitized, SHPO substitute used. Mapillary not used.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 4/3.5/3.5/4/4 = 3.80
Verdict: PASS
Largest discrepancy: South picture windows and green pine-motif shutters are pale/thin slabs and the pink-sandstone front chimney reads as a plain pale breast; massing, green side-gable roof, porches and ridge chimneys otherwise match Section 7/photos.
footprintProblem: none
