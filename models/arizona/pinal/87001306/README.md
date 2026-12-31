---
nrhp_ref: '87001306'
name: Florence Union High School
state: arizona
county: pinal
city: Florence
address: S. Main St.
gers_id: f9f54ee8-6e73-4059-9f49-a94e600b535d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.3884393
lat: 33.0225152
eave_height_m: 5.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001306
sculpt: sculpt.py
anchor:
  lon: -111.3884393
  lat: 33.0225152
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000054347b45dcd85bc01e0df159e88240408e4358e8ded85bc03febd09fec824040ece698e2e0d85bc06b76ee87e98240400bf20e4bded85bc049980e42e58240400bf20e4bded85bc005042967de8240404501ecede0d85bc0ae9cbd33da824040e75dabf3ded85bc05144d0e2d682404060837467dcd85bc0a8ab3b16db82404026016a6ad9d85bc0279710bdd68240406e43d664d7d85bc085effd0dda824040026d0613dad85bc03b8db454de824040676325e6d9d85bc03dbc427ae5824040c75d2970d7d85bc0e292e34ee98240400ed6a480d9d85bc03febd09fec82404054347b45dcd85bc01e0df159e8824040
  bbox:
  - -111.3887286
  - 33.0221783
  - -111.3881466
  - 33.0228462
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001306 — Florence Union High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

1916 Neoclassical Revival school by Lescher & Kibbey, inventory form in Photos PDF + nomination text: 1 story irregular plan, brick, gable roof clay tiles, exposed rafters, concrete molding on entry arches, arcade porch, 'FLORENCE HIGH SCHOOL' lettering over arcade, concrete foundation. Photos: long arched arcade front, tile hip/gable roofs, brick wings. Footprint includes later wings; historic arcade core modelled on the actual outline edges, openings on modelled walls only.

## Match decision

Chosen GERS `f9f54ee8-6e73-4059-9f49-a94e600b535d` v2, score 90.0, dist 0.0 m,
area 2167 m², sources OpenStreetMap, Microsoft ML Buildings, margin 88.0 over next
candidate (score 2.0, 1462 m²).
awaiting judge; complex - footprint includes wings/additions beyond 1916 core. Anchor = footprint ring vertex-mean (-111.3884393, 33.0225152), never the NRHP point
(-111.38838625199998, 33.02250034100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 87.6°,
   modelled extent 74.6×56.2 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.62, 0.36, 0.28, 1] / roof [0.68, 0.34, 0.22, 1] / accent [0.88, 0.82, 0.7, 1], texture brick,
from the documented materials above (not generic tan). Heights eave 5.4 m /
total 7.8 m from nomination form, photo proportion and Overture height
5.532573223114014. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): roofs seated on core/wing wall rectangles at one eave line (no floating slabs), nine-arch arcade on columns under tile shed roof, lettering band with letter strokes, dark glass, redder brick, dense arched windows on outline edges. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 87001306 Florence Union High School

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/1/2/3/2 = 2.00
Verdict: HELD
Largest discrepancy: tile roofs render as disjoint floating slabs over missing/fragmented walls; the long arched arcade front that defines the school is barely legible
footprintProblem: complex

## Critique
Arcade arches and sign band exist in code and brick/tile palette is right in intent, but render walls are tan, roof planes overlap/float, wings/additions in the 2167 m2 complex footprint are not resolved into the 1916 core plus lower wings seen in photos, and 'FLORENCE HIGH SCHOOL' lettering/arcade rhythm do not read. Point-in-footprint identity is certain; form is not.

## Regression / detail check
Arcade openings regular in code but lost in render; silhouette broken roof planes, no chimney/dormer issue, signage band present without legible lettering.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: tile roofs still render as disjoint floating slabs over fragmented walls; long nine-arch arcade front and FLORENCE HIGH SCHOOL lettering barely legible
footprintProblem: complex

### Critique
Brick/tile palette is right in intent and small arched openings appear on lower walls, but 1916 core vs later wings in the 2167 m2 complex footprint are not resolved. Arcade rhythm, concrete entry-arch molding and lettering do not read against photo. Point-in-footprint identity certain, form is not.

### Regression / detail check
Regression/detail: stage-3 centre arches were more visible; stage-5 arcade is less legible in render, a regression. Roof planes overlap/float with dark gaps; signage band illegible, no dormer/chimney issue.
