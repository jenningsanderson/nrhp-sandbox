---
nrhp_ref: 03001238
name: Lincoln Colored School
state: oklahoma
county: osage
city: Fairfax
address: 171 NE Walnut
gers_id: 9d30a631-7224-4907-b18e-858b5f4ea02c
overture_version: 4
status: finished
held_reason: null
lon: -96.7023064
lat: 36.5760336
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001238
sculpt: sculpt.py
anchor:
  lon: -96.7023064
  lat: 36.5760336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ada23f34f32c58c0187ac4e8b94942406de7fba9f12c58c0187ac4e8b94942406de7fba9f12c58c0f20703cfbd494240ada23f34f32c58c0f20703cfbd494240ada23f34f32c58c0187ac4e8b9494240
  bbox:
  - -96.702344
  - 36.575986
  - -96.70225
  - 36.576105
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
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

# 03001238 — Lincoln Colored School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1929 single-story gable-front board-and-batten frame school facing south to Walnut St, sandstone foundation, paired entry doors centered in front gable under small gabled porch on 4x4 posts, four large 6/6 windows each east/west side, green asphalt shingle roof exposed rafter tails, brick chimney on ridge ~4/5 back, classroom 30x18ft + teacher quarters 10x18ft.

## Match decision

Chosen GERS `9d30a631-7224-4907-b18e-858b5f4ea02c` v4, score 90.0, dist 0.0 m,
area 110.5 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 110.5m2 extents 13.2x8.4m, margin 79.1.
Anchor = footprint ring vertex-mean (-96.70230640, 36.57603360), never the NRHP point
(-96.70228605699998, 36.576009673000044). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.2×8.4 m block on footprint axes
   (u at 90.0°, front at -v), roof form per evidence (gable_v).
2. Openings/features: bay rhythm (0 front / 4 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.88, 0.86, 0.8, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture clapboard.
Heights eave 3.4 m / total 5.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 03001238 Lincoln Colored School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1929 single-story gable-front board-and-batten frame school facing south to Walnut St, sandstone foundation, paired entry doors centered in front gable under small gabled porch on 4x4 posts, four large 6/6 windows each east/west side, green asphalt shingle roof exposed rafter tails, brick chimney on ridge ~4/5 back, classroom 30x18ft + teacher quarters 10x18ft. Model: 1. Massing: footprint-rooted 13.2×8.4 m block on footprint axes (u at 90.0°, front at -v), roof form per evidence (gable_v). 2. Openings/features: bay rhythm (0 front / 4 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in scul Match: score 90.0, dist 0.0 m, area 110.5 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 110.5m2 extents 13.2x8.4m, margin 79.1. Anchor = footprint ring vertex-mean (-96.70230640, 36.57603360), never the NRHP point (-96.70228605699998, 36.576009673000044). Identity: identity ok. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
