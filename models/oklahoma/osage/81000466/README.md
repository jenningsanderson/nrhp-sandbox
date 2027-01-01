---
nrhp_ref: '81000466'
name: Drummond, Fred, House
state: oklahoma
county: osage
city: Hominy
address: 305 N. Price Ave.
gers_id: a13a97e2-b812-45f4-8efa-a34c26f4392c
overture_version: 2
status: finished
held_reason: null
lon: -96.39436431
lat: 36.41807103
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000466
sculpt: sculpt.py
anchor:
  lon: -96.39436431
  lat: 36.41807103
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000455fe6e03e1958c05febf769813542406a8654513c1958c08e41823d8135424076a73b4f3c1958c05e190a8e81354240ffe9060a3c1958c0641ef983813542408871edfa3b1958c06f4a79ad8435424082b1193b3c1958c0c248d4b0843542401771f03b3c1958c0ec51b81e85354240bdc392173e1958c03f7e254685354240b1a2ab193e1958c04527f0f3843542409e6230da3e1958c0bc9f090385354240455fe6e03e1958c05febf76981354240
  bbox:
  - -96.3944628
  - 36.4180066
  - -96.3942859
  - 36.4181297
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000466 — Drummond, Fred, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Drummond House Victorian eclectic three stories, first of huge sandstone blocks, upper frame originally shingled green/white now white, three bays wide, balcony over first-floor porch with circular section over steps, square turret with spire above second-story center door to balcony, square second-story front windows, angled bay south, dormers in photo.

## Match decision

Chosen GERS `a13a97e2-b812-45f4-8efa-a34c26f4392c` v2, score 90.0, dist 0.0 m,
area 197.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 197.6m2 extents 15.9x13.2m, margin 90.
Anchor = footprint ring vertex-mean (-96.39436431, 36.41807103), never the NRHP point
(-96.39438882799999, 36.41804163100005). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.9×13.2 m block on footprint axes
   (u at -2.4°, front at -v), roof form per evidence (hip).
2. Openings/features: bay rhythm (3 front / 4 side bays,
   3 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.72, 0.63, 0.5, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.88, 0.86, 0.8, 1] texture stone.
Heights eave 8.6 m / total 12.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 81000466 Drummond, Fred, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Drummond House Victorian eclectic three stories, first of huge sandstone blocks, upper frame originally shingled green/white now white, three bays wide, balcony over first-floor porch with circular section over steps, square turret with spire above second-story center door to balcony, square second-story front windows, angled bay south, dormers in photo. Model: 1. Massing: footprint-rooted 15.9×13.2 m block on footprint axes (u at -2.4°, front at -v), roof form per evidence (hip). 2. Openings/features: bay rhythm (3 front / 4 side bays, 3 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt. Match: score 90.0, dist 0.0 m, area 197.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint area 197.6m2 extents 15.9x13.2m, margin 90. Anchor = footprint ring vertex-mean (-96.39436431, 36.41807103), never the NRHP point (-96.39438882799999, 36.41804163100005). Identity: Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 10 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
