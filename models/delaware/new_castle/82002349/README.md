---
nrhp_ref: '82002349'
name: St. John the Baptist Roman Catholic Church
state: delaware
county: new_castle
city: Newark
address: 200 E. Main St
gers_id: 822fd9a6-7215-4d88-b952-2beb093a1d7c
overture_version: 2
status: finished
lon: -75.74533214166667
lat: 39.683892166666666
eave_height_m: 7.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002349
anchor:
  lon: -75.74533214166667
  lat: 39.683892166666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ab3bbb21b2ef52c03aa28c028ed7434074ebda83b5ef52c0ed1eea888dd74340eb1ed95cb5ef52c0c4a574fa8bd74340e5bdc51eb5ef52c0c4a574fa8bd74340f78777cab4ef52c020031ebd86d74340c2018816b4ef52c0f17e81c586d743407ab1e6b6b3ef52c00304183b86d74340f8ec6fbfb2ef52c0149d1b8986d743404ba6af8cb2ef52c0a30f4c2487d74340fef4faeeb1ef52c0d9c6e93587d7434046459c4eb2ef52c0175c188e8cd74340694c2d00b2ef52c01d8f19a88cd74340ab3bbb21b2ef52c03aa28c028ed74340
  bbox:
  - -75.7454538
  - 39.6837839
  - -75.7452352
  - 39.6840213
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 82002349 — St. John the Baptist Roman Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text Sec.7: one-story rectangular church, central entrance tower, three bays south front, red brick American common bond, pilasters forming five side bays flanking circular-arched stained-glass lancets, corner buttresses with corbelled courses/pyramidal roofs, rose window over main door, corbelled cornice, single-bay gabled porch, patterned slate gable roof, square frame cupola/belfry at south end of ridge (originally 50 ft tower). Photo p.1 viewed.

## Match decision

Top candidate chosen: exact name, point-in-footprint, score 115, 0 m, 376.6 m2, class church. Identity confident.
Chosen GERS 822fd9a6-7215-4d88-b952-2beb093a1d7c v2, score 115.0, dist 0.0 m,
area 376.6 m2, Overture name 'St. John the Baptist Roman Catholic Church', height 4.161290168762207.
NRHP point [-75.74527101199999, 39.683899471000075] (never the anchor). Anchor = footprint ring
vertex-mean (-75.74533214166667, 39.683892166666666), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   buttresses/dormers/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 16.5 m, from nomination story
count and photo proportions. Unseen elevations follow documented bay rhythm;
inferred elements are labelled in sculpt.py.

## Judge reviews

# Judge review — 82002349 (NJ19, separate critical judge)

Final scores: 4.0/4.0/3.5/3.5/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Entrance tower/cupola front is simplified — plain rose disc, no triple lancet in the gable, and the belfry is a dark box rather than a framed cupola.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Judged against nomination text/photos in cache-NC19 and a fresh render of candidate.gltf; wall colour assessed from the embedded texture/palette (wall material carries baseColorTexture, no baseColorFactor).

Identity: confident — exact-name church footprint, NRHP point inside it, 376.6 m2.
Massing/roof 4.0: one-story nave with steep slate gable, central entrance tower projection, gabled porch and pyramidal-capped cupola at the south ridge match the SW-elevation photo; total 16.5 m plausible against the original 50-ft tower note.
Openings/bays 4.0: rose window over the door, flanking front lancets, five stained-glass lancets per side between pilasters, three rear lancets; rose is a plain disc without tracery and the gable triple lancet is missing.
Features 3.5: side pilasters, corner buttresses with pyramidal caps, porch on columns and corbelled-cornice band all present; buttresses also at rear corners, cupola louvers minimal.
Materials/color 3.5: red-brick texture mean RGB ~(123,68,55), slate-grey roof, dark-blue accent plausible for stained glass; cream trim and dark cupola box are approximations.
Footprint fit 3.0: nave sits within the footprint but ANG=0 leaves a few degrees of tilt mismatch; porch columns spill south of the footprint edge (plan overlay checked).
Regression/regularity: five-bay side rhythm is regular; silhouette (cupola, buttress caps) matches photo, no invented spire.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
