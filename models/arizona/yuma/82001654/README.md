---
nrhp_ref: '82001654'
name: Riley, Clara Smith, House
state: arizona
county: yuma
city: Yuma
address: 734 2nd Ave.
gers_id: 080b6899-8c6e-4231-b01e-ff8a68604ebf
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62238085
lat: 32.7138664
eave_height_m: 3.4
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001654
sculpt: sculpt.py
anchor:
  lon: -114.62238085
  lat: 32.7138664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000094fab2b4d3a75cc0f804e4a6615b4040803e366ed6a75cc0aa398abd615b40407a394778d6a75cc0a0b1e54b5e5b40408ef5c3bed3a75cc0ee7c3f355e5b404094fab2b4d3a75cc0f804e4a6615b4040
  bbox:
  - -114.6224652
  - 32.7138125
  - -114.6222965
  - 32.7139203
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001654 — Riley, Clara Smith, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

One-and-a-half-story concrete block cast as rusticated stone, rectangular first story, high-pitched hipped roof with attic gable perpendicular to central ridge, originally L porch inset under roof on north and east, part enclosed leaving recessed entry, discrete windows/doors. Photo: hip roof, front attic gable, stone walls. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `080b6899-8c6e-4231-b01e-ff8a68604ebf` v4, score 27.1, dist 12.9 m,
area 181.0 m², height 5.073122978210449, sources ['Microsoft ML Buildings'], name None.
assumptive nearest <=25m with matching road (2nd Ave); identity_held. Neighbour north is Ewing House footprint, south is another house.
Anchor = footprint ring vertex-mean (-114.62238085, 32.71386640), never the NRHP point [-114.62216024799994, 32.71385288000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.6×15.6 m frame (u at -91.1°, front E at +v);
   modelled main mass u -5.5..5.5, v -7.3..7.3 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Chimney moved onto the rear ridge and rooted from eave height through the roof (was floating detached over the rear hip slope); inset L-porch built out with decks, beams, columns and enclosed front portion around the recessed entry.

Heights eave 3.4 m / total 6.1 m from nomination dimensions, story count and
photo proportion. Palette wall [0.55, 0.47, 0.4, 1], roof [0.48, 0.44, 0.4, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001654 Riley, Clara Smith, House

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/2/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Chimney floats detached above rear hip slope in render, and inset L-porch/recessed entry are reduced to a beam line
footprintProblem: none

## Critique
High-pitched hip roof, front attic gable/dormer perpendicular to ridge, one-and-a-half-story mass and rusticated-stone palette match photo. Openings are discrete but generic; enclosed porch portion not legible.

## Regression / detail check
Dormer/gable silhouette correct, no signage; floating chimney is a regression/detail defect. Identity assumptive nearest with matching road.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: openings are generic, rusticated-stone texture does not read, and identity is assumptive nearest
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Chimney now rooted on rear ridge instead of floating; inset L-porch built out with decks/beams/columns/enclosed portion around recessed entry; high-pitched hip and front attic gable match photo.

Regression/detail check: Vs stage-3: chimney/porch corrections; dormer/gable silhouette correct, windows regular discrete.
