---
nrhp_ref: '82001651'
name: Pancrazi House
state: arizona
county: yuma
city: Yuma
address: 432 S. Madison Ave.
gers_id: f5c7748f-9344-4c3c-ab26-af0941ba7e6e
overture_version: 2
status: held
held_reason: 'complex: rear 2-story mass identity'
lon: -114.61977165
lat: 32.71988829
eave_height_m: 3.7
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001651
sculpt: sculpt.py
anchor:
  lon: -114.61977165
  lat: 32.71988829
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d81d9c99aaa75cc0751f80d4265c4040c6223c90aba75cc010e445cb265c40408a66af88aba75cc059e432c9235c4040e4107173aaa75cc08363e0ca235c40400e901e75aaa75cc0c4526eec235c4040f1097ec0a8a75cc0ca575de2235c40401b892bc2a8a75cc075f16db0265c4040af9eee97aaa75cc09f701bb2265c4040d81d9c99aaa75cc0751f80d4265c4040
  bbox:
  - -114.6198464
  - 32.7198421
  - -114.6196748
  - 32.719935
publishable: false
footprint_problem: complex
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
  held_reason: 'complex: rear 2-story mass identity'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001651 — Pancrazi House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1905 one-and-a-half-story brick cottage, rectangular 55x25ft, pitched shingled gable extending across entire front width, shed roof below over porch on five turned columns, two-story rear addition c.1925 with sleeping porch, brick garage at rear (not modelled). Photo: front facade from east, shingled gable with small window. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `f5c7748f-9344-4c3c-ab26-af0941ba7e6e` v2, score 35.4, dist 4.6 m,
area 154.8 m², height 6.047738075256348, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
score>=34 nearest; footprint includes rear addition zone, modelled as lower rear mass.
Anchor = footprint ring vertex-mean (-114.61977165, 32.71988829), never the NRHP point [-114.61962642999998, 32.71991940500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.3×16.1 m frame (u at -90.1°, front E at +v);
   modelled main mass u -5.0..4.9, v 0.2..8.8 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.

Heights eave 3.7 m / total 6.3 m from nomination dimensions, story count and
photo proportion. Palette wall [0.58, 0.36, 0.3, 1], roof [0.42, 0.36, 0.3, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001651 Pancrazi House

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Front openings are sparse (two windows + door under porch) and brick/shingle material distinction is weak in render
footprintProblem: complex

## Critique
Steep front gable across facade, small gable window, shed porch roof on five columns, chimney and two-story rear addition are all present and recognisable vs photo. Footprint includes rear-addition zone, modelled as lower rear mass.

## Regression / detail check
Porch column count and gable window check out; no spurious dormer/signage. Openings regular, though side elevations are minimal.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.
