---
nrhp_ref: '99001068'
name: Cox, William, Building
state: arizona
county: pinal
city: CAsa Grande
address: 501 N. Marshall St.
gers_id: 5932ef32-4606-4fe7-bcd2-7f88416d9eb1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7516121
lat: 32.8785373
eave_height_m: 4.2
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001068
sculpt: sculpt.py
anchor:
  lon: -111.7516121
  lat: 32.8785373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f30f11ed19f05bc0fd9fc37c79704040b087403f1df05bc002aa6ee470704040d4f3c9e51af05bc05c7171546e704040e2db059417f05bc05867c6ec76704040f30f11ed19f05bc0fd9fc37c79704040
  bbox:
  - -111.7517851
  - 32.878367
  - -111.7514391
  - 32.8787075
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001068 — Cox, William, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

William Cox Building 1948, Section 7 + photos: one-story cast-concrete commercial building, low parapet around low-pitched gable roof, flat canopy suspended by steel tie rods above large display windows and transomed doors along two streetfronts, multiple tenant entrances (main corner entrance, four on Marshall, one on 4th).

## Match decision

Chosen GERS `5932ef32-4606-4fe7-bcd2-7f88416d9eb1` v1, score 90.0, dist 0.0 m,
area 552 m², sources OpenStreetMap, USGS Lidar, margin 81.9 over next
candidate (score 8.1, 1965 m²).
awaiting judge. Anchor = footprint ring vertex-mean (-111.7516121, 32.8785373), never the NRHP point
(-111.75164562699996, 32.87849673000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 56.8°,
   modelled extent 34.8×16.0 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.86, 0.82, 0.76, 1] / roof [0.52, 0.52, 0.5, 1] / accent [0.28, 0.3, 0.32, 1], texture ashlar,
from the documented materials above (not generic tan). Heights eave 4.2 m /
total 5.3 m from nomination form, photo proportion and Overture height
5.9. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): light concrete palette, low gable behind parapet with lighter roof, thick corner-wrapped canopy with tie rods to parapet, dense display windows/transom bands, four Marshall + corner/4th entrances. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 99001068 Cox, William, Building

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: flat canopy on steel tie rods and two-streetfront display-window/entrance rhythm barely legible; roof renders dark flat vs low-pitched gable behind low parapet
footprintProblem: none

## Critique
One-story cast-concrete block, parapet, large display windows and entrances match photos/Section 7 in kind; footprint 552 m2 point-in-footprint (score 90.0) is certain. Canopy exists in code but tie rods, transoms and multiple tenant entrances (corner + four Marshall + one 4th) are not readable, palette greyer/darker than light concrete.

## Regression / detail check
Storefront openings regular; silhouette low parapet correct, canopy detail missing, no chimney/dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: low-pitched gable behind low parapet still reads as flat grey slab merging with canopy; two-streetfront entrances/transoms small despite thicker corner-wrapped canopy and tie rods
footprintProblem: none

### Critique
One-storey cast-concrete block, parapet, denser display windows/transom bands, canopy and light concrete palette improve stage-3 and match Section 7/photo in kind. Footprint 552 m2 point-in-footprint (score 90.0) certain. Entrance count (corner + four Marshall + one 4th) not clearly legible.

### Regression / detail check
Regression/detail: canopy/tie rods/openings regularised with evidence, nothing deleted. Roof/canopy planes merge with dark band in render; no dormer/chimney/signage expected.
