---
nrhp_ref: '99001067'
name: Paramount Theatre
state: arizona
county: pinal
city: Casa Grande
address: 420 N. Florence St.
gers_id: 5b29ac8e-74f1-4a35-8ab5-eca2774cc687
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7524821
lat: 32.8782519
eave_height_m: 8.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001067
sculpt: sculpt.py
anchor:
  lon: -111.7524821
  lat: 32.8782519
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000094b1906f25f05bc0edc737256a704040a954e46b2af05bc0d3872ea86f704040e4dc26dc2bf05bc0169dd1fb6b7040409e0b23bd28f05bc0e2957f8868704040ce39d3df26f05bc031ddda786670404094b1906f25f05bc0edc737256a704040
  bbox:
  - -111.752677
  - 32.8781272
  - -111.7522849
  - 32.8784075
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001067 — Paramount Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

Paramount Theatre 1929, Section 7 + photos: two-story brick, approx 50 ft wide x 110 ft long, scored stucco Spanish Colonial Revival front with corner towers with ocular windows and pyramidal red clay tile roofs, red clay-tile awning on knee-braces between towers, three 16-light second-story casements, central ticket office with lighted marquee flanked by plate-glass storefronts, 'PARAMOUNT' sign band. Named Overture footprint matches 50x110 ft plan.

## Match decision

Chosen GERS `5b29ac8e-74f1-4a35-8ab5-eca2774cc687` v1, score 64.0, dist 1.0 m,
area 505 m², sources OpenStreetMap, USGS Lidar, margin 25.8 over next
candidate (score 38.2, 695 m²).
awaiting judge. Anchor = footprint ring vertex-mean (-111.7524821, 32.8782519), never the NRHP point
(-111.752606905, 32.87840072900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -33.2°,
   modelled extent 34.1×14.8 m, front -u), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.92, 0.88, 0.8, 1] / roof [0.68, 0.34, 0.22, 1] / accent [0.3, 0.22, 0.2, 1], texture ashlar,
from the documented materials above (not generic tan). Heights eave 8.0 m /
total 10.6 m from nomination form, photo proportion and Overture height
12.0. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): front rebuilt legible: enlarged corner towers/ocular windows/tile caps, PARAMOUNT band with letter strokes, marquee+ticket booth, three casements, storefronts; low gable auditorium roof behind parapet replaces red slab; dense side openings. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 99001067 Paramount Theatre

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: auditorium roof modelled as a large red pitched slab; Spanish Colonial front with corner towers, marquee and PARAMOUNT sign does not read in render (front on far side, towers token)
footprintProblem: none

## Critique
Footprint matches documented 50x110 ft plan (505 m2, named Overture, score 64.0) and towers/ocular windows/awning/marquee/sign band/storefronts exist in code. But visible massing is a blank long block with wrong roof form, three 16-light casements and ticket-office/storefront rhythm not legible, scored-stucco front color washed to tan.

## Regression / detail check
Front openings coded but not verifiable in render; silhouette towers underscaled, signage band present without legible lettering, no chimney/dormer expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Spanish Colonial front with corner towers, ocular windows, marquee and PARAMOUNT sign is on far side/illegible; auditorium red gable slab dominates and side wall nearly blank
footprintProblem: none

### Critique
Footprint matches documented 50x110 ft plan (505 m2, named Overture, score 64.0) and towers/awning/marquee/sign/storefronts exist at front edge. Three 16-light casements, ticket-office/storefront rhythm and scored-stucco front do not read in render; roof behind parapet still wrong emphasis.

### Regression / detail check
Regression/detail: towers/sign/marquee enlarged and side openings claimed, but visible side remains sparse vs stage-3; no evidenced deletion in code. Signage letter strokes illegible, towers token; no chimney/dormer expected.
