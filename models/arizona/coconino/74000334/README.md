---
nrhp_ref: '74000334'
name: El Tovar Hotel
state: arizona
county: coconino
city: Grand Canyon
address: Grand Canyon National Park, Rte. 8A
gers_id: 42188571-0564-41fc-89e9-ee15b2eac60d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.13753862
lat: 36.05747334
eave_height_m: 10.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000334
sculpt: sculpt.py
anchor:
  lon: -112.13753862
  lat: 36.05747334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d0000004fbcb9aece085cc0ace9d55b5e074240819df6efd5085cc0d1cb28965b074240700a2b15d4085cc026299fd44d07424029c0c128d2085cc0672c9ace4e074240ca2ab693d2085cc024a7655a51074240416150a6d1085cc065f217c451074240062ffa0ad2085cc06370de495507424083b23a83d0085cc0c86361e355074240f59b2e30d0085cc070dc18f153074240853474fdcc085cc0fe34a44055074240c8467b17ca085cc07fea69d14c074240e734b0fac8085cc0389ac8714c074240053aeeefc7085cc05bfae1314d074240acda7faec7085cc00dfb3db14e074240d436b4b7ca085cc0cd902a8a57074240acda7faec7085cc03e46d49f58074240ffd53e78c8085cc0aca11eec5e07424098327040cb085cc0005efaf25d074240634dc00acb085cc0614d0a9865074240394778d6c9085cc06752f98d65074240280a99d0c9085cc09027936467074240ce001764cb085cc0b3cf63946707424020fcd52dcc085cc09b594b0169074240144b8050cd085cc059c6e1276907424079831e20ce085cc095e4caea67074240907a9972cf085cc0b387ac2468074240d7851f9ccf085cc02b7cc73a6607424019d70979ce085cc0670a421e660742404fbcb9aece085cc0ace9d55b5e074240
  bbox:
  - -112.1380577
  - 36.0570204
  - -112.1371876
  - 36.0578966
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000334 — El Tovar Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

El Tovar: dark log-slab siding, stone foundations/masonry, central hip roof with bracketed eaves under shingle-wrapped wood turret (defining silhouette), three-story north/south wings with mansard roofs pierced by dormers stepping to terraces, east entrance porch with gable/hipped roof and L-shaped stone walls, canyon porches on peeled log posts, paired casements with transoms, stone chimneys. Text+photo viewed.

## Match decision

Chosen GERS `42188571-0564-41fc-89e9-ee15b2eac60d` v2, score 115.0, dist 0.0 m,
area 3541.9 m², name 'El Tovar Hotel', sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'El Tovar Hotel'"]. awaiting judge.
Anchor = footprint ring vertex-mean (-112.13753862, 36.05747334), never the NRHP point [-112.13772305099997, 36.05749600100006].
Modelled rect 61.6×53.0 m on footprint PCA axes (u at 84.7°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 11, sides 7, floors [(1.0, 3.0), (4.0, 6.2), (7.2, 9.2)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.32, 0.22, 0.15, 1] / roof [0.38, 0.3, 0.24, 1] / accent [0.55, 0.48, 0.4, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 10.5 m / total 15.5 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

dormers reseated into wing front slopes; turret base embedded, cone+windows legible; detached stone perimeter ring replaced by stone base bands on each mass; entrance porch attached to central front; chimneys trim, windows dark. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 74000334 El Tovar Hotel (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: dormers float detached in air above the roofs and the defining shingle-wrapped turret/mansard wings are not legible
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Exact-name point-in-footprint match is excellent and winged 3-story mass/hip roofs are present, but mansard roofs pierced by dormers, bracketed eaves, entrance porch and canyon porches on log posts do not read; windows are small generic slots vs paired casements with transoms. Dark log-slab/stone palette in sculpt.py is right (render tan ignored).

## Regression / detail check
Floating dormer boxes are a clear detached-element regression; perimeter stone ring reads as detached fence; chimneys evidenced; window rhythm regular but undersized; turret silhouette effectively missing.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: mansard wings and shingle-wrapped turret still barely legible; wing roofs read as hips with tiny reseated dormers
footprintProblem: none

### Critique
Stage-5 reseated dormers into slopes, embedded turret base, replaced detached stone ring with base bands, attached entrance porch, darkened windows. Exact-name point-in-footprint match excellent and winged 3-storey mass present, but turret is a tiny central cone, dormers/paired casements with transoms are minute slots, canyon porches on log posts do not read. Dark log-slab/stone palette correct (renderer tan ignored).

### Regression / detail check
Floating dormers and detached perimeter ring regressions fixed vs stage-3. Window rhythm regular but undersized; chimneys evidenced; turret silhouette still weak, no invented signage.
