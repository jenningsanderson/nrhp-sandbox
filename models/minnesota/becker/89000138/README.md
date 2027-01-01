---
nrhp_ref: '89000138'
name: Edgewater Beach Cottages
state: minnesota
county: becker
city: Detroit Lakes
address: 321 Park Lake Blvd.
gers_id: 67eb95c8-2fb6-4e77-8eae-18d74df80580
gers_ids:
- 67eb95c8-2fb6-4e77-8eae-18d74df80580
- 91a056e2-22f3-4dd7-a72a-0f021853b680
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: cottage footprint assignment inferred'
lon: -95.841315
lat: 46.80414659
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000138
sculpt: sculpt.py
anchor:
  lon: -95.841315
  lat: 46.80414659
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d86322a5d9f557c0eb28bd25ef6647408a085adcdaf557c01c9f24b8ec66474084060720daf557c00477fb07ec664740aee1d869daf557c01c018173eb664740859675ffd8f557c0a6eac31fea664740aa166c7ed7f557c0336b2920ed664740d86322a5d9f557c0eb28bd25ef664740
  bbox:
  - -95.8414832
  - 46.8040199
  - -95.8411348
  - 46.8042764
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: cottage footprint assignment inferred'
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000138 — Edgewater Beach Cottages

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937-38 stovewood (short log sections in concrete/mortar, cut ends exposed) cottages, stone foundations, asphalt-shingle gables, large overhanging bracketed eaves. Cottage 1A-1B: one story intersecting gables, two units joined by screened porch, lakeside two screened porches, west gable 4 six-light casements in a row + board-and-batten gable, north casement series, east 3 windows, masonry fireplace. Cottage 3: rectangular symmetrical one story gable, fully screened porch at west gable end, N/S 4 casements + sliding pair, east gable pair. Photo Cottage 1A-1B viewed.

## Match decision

Two contributing cottages modelled together: GERS 67eb95c8 score 28.9 dist 11.1m area 140.3m2 (larger, intersecting-gable form = 1A-1B) and 91a056e2 score 28.1 dist 11.9m area 95.8m2 (smaller = Cottage 3); 1452.4m2 NW candidate rejected (condominium complex replacing chateau/grounds). identity_held: which footprint is which cottage inferred by size/form.
Anchor = footprint ring vertex-mean (-95.84131500, 46.80414659), never the NRHP point [-95.84142828299997, 46.804271992000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.3x13.9 m frame (u at 56°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 3.4 m / total 5.6 m from story count, nomination dimensions and photo proportion.
Palette wall [0.62, 0.52, 0.4, 1] roof [0.3, 0.28, 0.26, 1] accent [0.45, 0.36, 0.28, 1] texture stone, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 89000138 Edgewater Beach Cottages

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.5/3.0/3.0/3.0/2.5 = 3.0
Verdict: HELD
Largest discrepancy: which footprint is Cottage 1A-1B vs Cottage 3 is inferred by size/form, and screened porches are open slabs rather than screened enclosures
footprintProblem: unsure-match

Massing/roof: two one-story gabled cottages, larger with intersecting gables, smaller rectangular, with overhanging eaves — recognisable against text/photos. Openings/bays: west-gable four casements and Cottage 3 N/S four-plus-sliding rhythm are present; Cottage 1A-1B east three windows missing and Cottage 3 east pair is one wide window. Features: porch slabs/columns, brackets and fireplace chimneys present; two lakeside screened porches on 1A-1B collapse to one open porch, board-and-batten gable absent. Materials/color: brown stovewood-toned walls/asphalt roof plausible but cut-log stovewood texture is not readable (stone texture). Footprint fit: two contributing footprints modelled together, assignment inferred, condominium candidate rightly rejected.

Regression/detail check: Stage-3 porches/brackets/chimneys preserve casement regularity; silhouette gables/porches correct in kind, no dormers/signage invented.
