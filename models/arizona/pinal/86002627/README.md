---
nrhp_ref: '86002627'
name: Harvey--Niemeyer House
state: arizona
county: pinal
city: Florence
address: 1613 Main St.
gers_id: 2d687c36-e7db-4690-bbbc-ded02d3c6c80
overture_version: 4
status: finished
held_reason: null
lon: -111.387752
lat: 33.02934785
eave_height_m: 3.8
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002627.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002627.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002627
sculpt: sculpt.py
anchor:
  lon: -111.387752
  lat: 33.02934785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007da7131ad2d85bc074e0e69ebf83404090d6bdbacfd85bc0985aa5aabf83404036d373c1cfd85bc0c61451b8c383404023a4c920d2d85bc0a29a92acc38340407da7131ad2d85bc074e0e69ebf834040
  bbox:
  - -111.3878252
  - 33.0292853
  - -111.3876788
  - 33.0294104
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 86002627 — Harvey--Niemeyer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text Section 7 + Florence form + photo looking northwest viewed: c.1874 one-story T-plan adobe core 42x45ft, originally flat then 1892 fired-brick veneer north/south/east + hipped shingle roof, front porch turned posts, rear frame/board-batten addition 1936 across back, two masonry chimneys (NW living-room corner + between bedroom/dining), tall narrow single doors/windows well surrounded by wall, four-panel doors, 6/6 double-hung windows, zaguan entry hall, corner fireplace.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Score 38.8 dist 1.2m area 184.8m2 13.7x13.5m matching documented 12.8x13.7m, margin 24.4.

Chosen GERS `2d687c36-e7db-4690-bbbc-ded02d3c6c80` v4, score 38.8,
dist 1.2 m, area 184.8 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.387752, 33.02934785), never the NRHP point
(-111.38766691299998, 33.02935796700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -89.4°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.66, 0.36, 0.28, 1] texture `brick` (documented material,
not generic tan), roof [0.44, 0.34, 0.24, 1], accent [0.2, 0.16, 0.12, 1].
Heights eave 3.8 m / total 5.9 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Judge reviews

# Independent judge — 86002627 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: fired-brick veneer (north/south/east) renders as flat beige stucco and both masonry chimneys are oversized
footprintProblem: none

## Critique
T-plan one-storey mass, hipped shingle roof, front porch on turned posts, rear board-and-batten addition mass and two chimneys match Section 7; tall narrow openings are present though sparse in view, zaguan/corner fireplace are interior and correctly not modelled. Footprint score 38.8, 184.8m2, 13.7x13.5m matching documented 42x45ft, margin 24.4 — strong fit.

## Regression / detail check
Stage 3 = candidate. No regression: porch/chimneys are documented silhouette details, windows regular, no invented dormers/signage; only chimney scale and brick material flatten identity.
