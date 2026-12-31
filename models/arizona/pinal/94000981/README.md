---
nrhp_ref: '94000981'
name: Magma Hotel
state: arizona
county: pinal
city: Superior
address: 100--130 Main St.
gers_id: 90c26a05-9698-4d36-bf27-727adbc939bf
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.0964714
lat: 33.2939379
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000981.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000981.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000981
sculpt: sculpt.py
anchor:
  lon: -111.0964714
  lat: 33.2939379
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d770ec342dc65bc0eb43cd469da54040783aa1212dc65bc0271aff999ca54040eacda8f92ac65bc0c1c41f459da54040cc6c46bc2bc65bc041159227a4a540405ad93ee42dc65bc03b2a487da3a54040d770ec342dc65bc0eb43cd469da54040
  bbox:
  - -111.096551
  - 33.2938416
  - -111.096373
  - 33.2940721
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000981 — Magma Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

Magma Hotel complex, Section 7 + photos: 1912 two-story concrete + 1916 two-story adobe (stuccoed, segmented curvilinear parapet with Spanish tile eaves, six upper windows across front, storefronts below) + 1923 three-story faced-brick addition with 'MAGMA HOTEL' in colored brick, courtyard entry, flat roll roofs. Matched footprint is one portion of the complex; modelled as brick three-story section adjoining stucco two-story section with parapets, storefronts and sign band.

## Match decision

Chosen GERS `90c26a05-9698-4d36-bf27-727adbc939bf` v1, score 90.0, dist 0.0 m,
area 294 m², sources OpenStreetMap, margin 54.4 over next
candidate (score 35.6, 498 m²).
awaiting judge; complex/partial - point-in-footprint portion only, adjoining hotel sections are neighbouring footprints. Anchor = footprint ring vertex-mean (-111.0964714, 33.2939379), never the NRHP point
(-111.09647865399995, 33.293942972000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -79.5°,
   modelled extent 23.6×12.5 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.62, 0.36, 0.3, 1] / roof [0.4, 0.38, 0.36, 1] / accent [0.88, 0.8, 0.68, 1], texture brick,
from the documented materials above (not generic tan). Heights eave 7.0 m /
total 9.6 m from nomination form, photo proportion and Overture height
None. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): dark glass accent, six upper windows on stucco section, stepped curvilinear parapet with tile eaves, regular storefronts/entries, MAGMA HOTEL band with letter strokes, dense side/rear windows; complex/partial retained. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 94000981 Magma Hotel

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/1/1/2/2 = 1.80
Verdict: HELD
Largest discrepancy: only one portion of the three-part complex is modelled and it renders as two near-blank tan blocks - six upper windows, storefronts, curvilinear parapet and MAGMA HOTEL brick lettering do not read
footprintProblem: complex

## Critique
Two-/three-story height step and flat roofs are present and sign band/storefront awning exist in code, but render openings are almost absent on visible walls, brick vs stucco sections are not distinguished by color, and adjoining 1912/1916/1923 sections in neighbouring footprints are missing. Point-in-footprint identity for this portion is certain; complex completeness is not.

## Regression / detail check
Window rhythm effectively absent in render vs regular hotel bays in photos; silhouette parapets flat/undifferentiated, signage band illegible, no dormer/chimney issue.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: only one portion of three-part complex modelled; stepped parapet is not segmented curvilinear with tile eaves, MAGMA HOTEL lettering illegible, brick vs stucco sections not distinguished
footprintProblem: complex

### Critique
Two-/three-storey height step, flat roofs, denser upper windows, storefronts/entries and sign band improve stage-3 blank blocks. Six upper windows, courtyard entry and adjoining 1912/1916/1923 sections still not resolved; palette brick in README but stucco section same wall treatment. Point-in-footprint identity for portion certain, complex completeness is not.

### Regression / detail check
Regression/detail: openings regularised with evidence, nothing deleted. Parapet/signage detail token, windows bowtie; no dormer/chimney issue or black bands.
