---
nrhp_ref: 08000810
name: Sedona Ranger Station
state: arizona
county: coconino
city: Sedona
address: Brewer Rd. S. of Hart Rd.
gers_id: 2b35fb8d-b270-4f91-8e23-308e17e47caf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.76627234
lat: 34.86458137
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000810.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000810.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000810
sculpt: sculpt.py
anchor:
  lon: -111.76627234
  lat: 34.86458137
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000d1e000440bf15bc081fee7d5a56e4140fb37d49409f15bc0d5720c6da56e41403d9d2b4a09f15bc056cfee35a96e41405424157c09f15bc04815c5abac6e41403d9d2b4a09f15bc06c8f83b7ac6e41409ca2c8ff09f15bc07731cd74af6e4140c4a574fa0bf15bc07d981826ae6e4140e27904920bf15bc07e703e75ac6e414018ec866d0bf15bc0efe3688eac6e4140e80bc62d0bf15bc0969e9f98ab6e414042caf4f00af15bc0f1c1c650a96e4140d1e000440bf15bc081fee7d5a56e4140
  bbox:
  - -111.7663561
  - 34.8644234
  - -111.766192
  - 34.8647295
publishable: false
footprint_problem: complex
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

# 08000810 — Sedona Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Main resource residence (barn+pumphouse subsidiary, not modelled): one-story wood-frame Bungalow, horizontal siding, red sandstone/concrete foundation, large moderately pitched hip roof with end gable over east portion and shed sections, screened front porch 14.5x5.75ft with shed roof and 3 red sandstone steps, central brick chimney, multi-pane/1/1 windows in pairs/groups. Text+photo1 viewed.

## Match decision

Chosen GERS `2b35fb8d-b270-4f91-8e23-308e17e47caf` v2, score 58.3, dist 11.7 m,
area 321.3 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 11.7m', 'polygon-overlap 1.00 of footprint']. complex: 3 resources; modelled residence only, identity_held among polygon-overlap candidates.
Anchor = footprint ring vertex-mean (-111.76627234, 34.86458137), never the NRHP point [-111.76642517853462, 34.86438632281756].
Modelled rect 23.0×10.1 m on footprint PCA axes (u at -88.9°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 6, sides 3, floors [(0.9, 2.6)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.55, 0.48, 0.38, 1] / roof [0.35, 0.3, 0.28, 1] / accent [0.6, 0.25, 0.18, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 3.2 m / total 5.4 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

shrunk merged 23m mass to 16.8x8.6m residence centred in footprint; red X panes -> paired dark-glass 1/1 windows; screened porch rebuilt at documented 4.42x1.75m attached with screen panels+steps; chimney/foundation no longer red accent. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 08000810 Sedona Ranger Station (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: complex of 3 resources with residence identity_held among polygon-overlap candidates; 321m2 footprint/23m modelled length oversize for the residence
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Hip roof with end-gable portion, screened-porch suggestion, central chimney and red foundation band are legible, but porch is small/thin-posted vs documented 14.5x5.75ft screened porch with sandstone steps. Windows render red X panes, not multi-pane/1/1 pairs/groups; red accent overused. Barn/pumphouse correctly excluded but that caps footprint fit.

## Regression / detail check
Red window panes are a materials regression; bay rhythm regular but sparse; chimney evidenced; no dormers/signage invented; porch elements thin/detached-looking.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: complex of 3 resources with residence identity_held among polygon-overlap candidates; modelled residence centred in oversize 321m2 footprint
footprintProblem: complex

### Critique
Stage-5 shrank 23m mass to 16.8x8.6m, replaced red X panes with paired dark 1/1 windows, rebuilt screened porch at documented 4.42x1.75m with steps, muted chimney/foundation. Hip-plus-end-gable mass and central chimney read in both views; porch still renders as triangular shard assembly and windows as X shards. Barn/pumphouse correctly excluded, capping footprint. Palette siding/red sandstone foundation documented.

### Regression / detail check
Red-pane regression removed vs stage-3; no detached elements, though porch geometry is irregular. Bay rhythm regular; chimney evidenced; no invented dormers/signage.
