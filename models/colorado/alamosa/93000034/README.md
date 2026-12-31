---
nrhp_ref: 93000034
name: Denver and Rio Grande Railroad Depot
state: colorado
county: alamosa
city: Alamosa
address: 610 State St.
gers_id: 438b5bbf-325a-461d-ba14-918fa717c87f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.86505833000001
lat: 37.466745079999995
eave_height_m: 7.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000034
sculpt: sculpt.py
anchor:
  lon: -105.86505833000001
  lat: 37.466745079999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b866e1a15e775ac09ea74b10bfbb424064517d8c5e775ac0fb6fca81c3bb4240876643a360775ac08a2ab28cc3bb42401c261aa460775ac029f922ebbabb42405f80d82d5d775ac023f433f5babb424024db54385d775ac011418b5bbbbb424003a4ece357775ac05f3af768bbbb42400fc5d3e157775ac05124a996bebb42401ed665425d775ac05124a996bebb4240475513445d775ac0b0e42a16bfbb4240b866e1a15e775ac09ea74b10bfbb4240
  bbox:
  - -105.8652735
  - 37.4666418
  - -105.8647389
  - 37.4669052
publishable: false
footprint_problem: L footprint rectangle
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000034 — Denver and Rio Grande Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; L-plan rectangle. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Two-story L-plan depot 1908 south +1930 west sections, 1-story freight extension east, buff face brick tiled hipped roofs, wooden canopies both facades posts, main entrance east. Photo 1 viewed: long depot hip roof canopy.

## Match decision

Chosen GERS `438b5bbf-325a-461d-ba14-918fa717c87f` v3, score 37.1, dist 2.9 m,
area 737.5 m², name Alamosa Welcome Center, sources ['OpenStreetMap', 'Microsoft ML Buildings']. dist2.9m score37.1 named Welcome Center.
Anchor = footprint ring vertex-mean (-105.86505833000001, 37.466745079999995), never the NRHP point [-105.86530622599997, 37.46676224600003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.6×21.3 m block on footprint axes (u at 180.0°,
   front at +v), hip roof, eave 7.2 m / total 9.2 m.
2. Openings/features: 7 front bays, 2 floor(s), features: canopy porch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.62, 0.36, 0.28, 1],
   texture buff brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 93000034 Denver and Rio Grande Railroad Depot

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: L-plan with 2-story sections plus 1-story freight extension flattened to uniform 2-story block under one huge tiled hip roof; canopy present but section heights/plan lost.
footprintProblem: L footprint rectangle
