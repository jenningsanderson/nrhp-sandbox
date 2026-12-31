---
nrhp_ref: '87000613'
name: Cactus Press--Plaza Paint Building
state: arizona
county: yuma
city: Yuma
address: 30--54 E. Third St.
gers_id: 7077d84c-399c-4922-b963-957e7ce4581b
overture_version: 2
status: held
held_reason: merged rear parcels
lon: -114.61900001
lat: 32.72269361
eave_height_m: 4.6
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000613
sculpt: sculpt.py
anchor:
  lon: -114.61900001
  lat: 32.72269361
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000de02098a9fa75cc02cf015dd7a5c4040c0a442869fa75cc07a0327367a5c40403aa869bc99a75cc07fd4cb947b5c4040054df0f299a75cc04b468435845c4040c8b83d9c9ba75cc01661d4ff835c4040637d03939ba75cc07b88a130835c4040500cdaf59ca75cc0abde2b04835c40403fcffaef9ca75cc094e41478825c4040dfc325c79da75cc0f9f13c5d825c404032d989dc9da75cc0993ff042845c40406d927aaa9ea75cc0930cef28845c4040f01472a59ea75cc0ec8502b6835c4040ef98709ea0a75cc0bda54176835c4040ef535568a0a75cc0542f09617f5c4040bab65ca29fa75cc083e1b77c7f5c4040de02098a9fa75cc02cf015dd7a5c4040
  bbox:
  - -114.6191784
  - 32.7224796
  - -114.6187583
  - 32.7227863
publishable: false
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: merged rear parcels
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000613 — Cactus Press--Plaza Paint Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

c.1927 one-story Spanish Colonial Revival poured-concrete commercial building 100x60ft, curvilinear five-bay arched arcade dominating front, stepped parapet with cap row, plaster ornaments at arches and flower pots on parapet, five bays of plate-glass display windows with wood-frame doors and transom row, ten-bay storefront with five entries, flat roof, small rear west addition. Photo: arcade storefronts with signage (lettering not modelled). Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `7077d84c-399c-4922-b963-957e7ce4581b` v2, score 34.4, dist 5.6 m,
area 1034.1 m², height 4.59962797164917, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Yuma School of Beauty.
score>=34 nearest, named Yuma School of Beauty (documented long-term tenant); footprint 39x34m/1034m2 merged with rear parcels vs 100x60ft block, modelled front block at north edge.
Anchor = footprint ring vertex-mean (-114.61900001, 32.72269361), never the NRHP point [-114.61923227099999, 32.722707342000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.8×32.6 m frame (u at 7.9°, front N at +v);
   modelled main mass u -14.7..21.1, v -4.1..10.2 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Front block resized to documented 100x60 ft (30.48x18.29 m, front-aligned in merged footprint); five documented entries modelled (one per bay beside display window), plaster arch ornaments and parapet flower pots added.

Heights eave 4.6 m / total 5.3 m from nomination dimensions, story count and
photo proportion. Palette wall [0.86, 0.8, 0.7, 1], roof [0.6, 0.35, 0.27, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 87000613 Cactus Press--Plaza Paint Building

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/4/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Footprint merged with rear parcels (39x34 m/1034 m2); modelled front block is wider/shallower than documented 100x60 ft and only four doors for five documented entries
footprintProblem: merged

## Critique
One-story flat-roof commercial block with five-bay arched arcade on piers, stepped parapet with central rise, plate-glass display windows and transom row matches photo (arcade on far side of render). Plaster ornaments/flower pots on parapet missing; signage correctly not modelled.

## Regression / detail check
Arcade bay rhythm regular, arches correct silhouette; no invented chimney/dormer. Named tenant footprint supports identity.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: footprint merged with rear parcels and flat roof renders saturated red; ornaments/flower pots token
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Front block resized to documented 100x60 ft front-aligned, five entries modelled, plaster arch ornaments and parapet flower pots added; five-bay arched arcade, stepped parapet, display windows/transoms match photo. Score>=34 named tenant footprint.

Regression/detail check: Vs stage-3: size/entry/ornament corrections; arcade arches regular, signage correctly not modelled.
