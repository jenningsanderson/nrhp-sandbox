---
nrhp_ref: 07001099
name: Hart Store
state: arizona
county: coconino
city: Sedona
address: 100 Brewer Rd.
gers_id: 39453887-89e7-4d6a-a745-e6bc65a11e79
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.76491932
lat: 34.86437632
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001099
sculpt: sculpt.py
anchor:
  lon: -111.76491932
  lat: 34.86437632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5e171f6f3f05bc070c108d0a56e4140a0a696adf5f05bc0b1ca3b3da56e4140062a8826f5f05bc0a2293bfda06e4140f5c4ce6ff3f05bc060200890a16e4140c5e171f6f3f05bc070c108d0a56e4140
  bbox:
  - -111.764995
  - 34.864288
  - -111.7648582
  - 34.8644352
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001099 — Hart Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

1926 one-story wood-frame store; stucco+horizontal clapboard, wide corner boards, moderately pitched side-gable corrugated metal roof, exposed rafter tails/open eaves, elongate 6/6 windows, small front-gable porte-cochere on thick round posts, shed roof over partially enclosed re-entrant front porch. Text+photo1 viewed.

## Match decision

Chosen GERS `39453887-89e7-4d6a-a745-e6bc65a11e79` v2, score 20.8, dist 19.2 m,
area 142.7 m², name 'Hummingbird House Sedona', sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 19.2m']. identity_held: assumptive nearest 19.2m, current name Hummingbird House; no road-name score evidence.
Anchor = footprint ring vertex-mean (-111.76491932, 34.86437632), never the NRHP point [-111.7652, 34.86437999900005].
Modelled rect 12.6×9.6 m on footprint PCA axes (u at -89.2°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 5, sides 3, floors [(0.9, 2.7)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.82, 0.76, 0.62, 1] / roof [0.45, 0.52, 0.48, 1] / accent [0.25, 0.2, 0.15, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 3.4 m / total 5.2 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

side-gable lowered (ridge 4.95, overhang 0.25); porte-cochere attached with thick r=0.26 round posts; black accent eave/sign band and brackets removed; elongate windows narrowed to 0.85 dark glass. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 07001099 Hart Store (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity unproven (assumptive nearest 19.2m, score 20.8, now 'Hummingbird House') and roof reads oversize hip-like rather than moderately pitched side-gable
footprintProblem: wrong-building

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
One-story store mass and front porte-cochere/porch are present, but porte posts render thin/paired, not the documented thick round posts; elongate 6/6 windows are generic dark X panes. Palette (pale stucco/clapboard, green-grey corrugated roof) is plausible from sculpt.py; renderer tan shading ignored.

## Regression / detail check
Black band under front eave; window regularity acceptable but panes oversize; no unevidenced chimney/dormer/signage; porch roof plane slightly detached from wall.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity unproven (assumptive nearest 19.2m, score 20.8, now Hummingbird House) and roof still reads oversize hip-like rather than moderately pitched side-gable
footprintProblem: wrong-building

### Critique
Stage-5 lowered ridge, attached porte-cochere on thick round posts, removed black eave/sign band and narrowed elongate windows to dark glass, all improvements vs stage-3. But render (both views) still shows a dominant hip-like roof mass, sparse X-shard panes, and no re-entrant shed porch legibility. Palette stucco/clapboard with green-grey metal roof is documented (renderer tan ignored). Identity cap holds footprint at 2.

### Regression / detail check
No floating elements added; window rhythm regular but panes render as irregular X shards, a detail defect. No invented dormer/chimney/signage; porte-cochere posts now attached.
