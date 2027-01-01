---
nrhp_ref: '94000482'
name: Hominy Armory
state: oklahoma
county: osage
city: Hominy
address: 201 N. Regan St.
gers_id: 99fbe882-3ac6-44d8-af14-aae624644aa2
overture_version: 4
status: finished
held_reason: null
lon: -96.39577206
lat: 36.41700761
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000482
sculpt: sculpt.py
anchor:
  lon: -96.39577206
  lat: 36.41700761
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fc8458a2581958c00eb10b5064354240bbdae5b6581958c0147f6f2e593542403cd22a44511958c014515d0a59354240d17af832511958c0b0f6c14362354240833c71ef501958c08677144262354240303e16ec501958c079c3222b64354240fc8458a2581958c00eb10b5064354240
  bbox:
  - -96.3960397
  - 36.4167798
  - -96.3955641
  - 36.4171238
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

# 94000482 — Hominy Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Hominy Armory WPA 1935-37 single-story randomly laid rusticated sandstone, rolled asphalt roofs concrete coping, barrel-roofed drill hall axis parallel N Regan + flat-roofed admin/garage east, projecting pediment portal with eagle bas-relief + National Guard Armory plaque + Thunderbird sign, pediment pilasters, groups of four elongated windows flanking portal, south four garage doors + drill hall overhead door with crossed-rifles relief, curving parapet + flat-topped piers.

## Match decision

Chosen GERS `99fbe882-3ac6-44d8-af14-aae624644aa2` v4, score 90.0, dist 0.0 m,
area 1538.9 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 1538.9m2 extents 42.2x37.6m, margin 90.
Anchor = footprint ring vertex-mean (-96.39577206, 36.41700761), never the NRHP point
(-96.39563202399995, 36.41695683800003). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.2×37.6 m block on footprint axes
   (u at 179.3°, front at -v), roof form per evidence (armory_h).
2. Openings/features: bay rhythm (8 front / 6 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.72, 0.63, 0.5, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 6.2 m / total 9.0 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 94000482 Hominy Armory
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Hominy Armory WPA 1935-37 single-story randomly laid rusticated sandstone, rolled asphalt roofs concrete coping, barrel-roofed drill hall axis parallel N Regan + flat-roofed admin/garage east, projecting pediment portal with eagle bas-relief + National Guard Armory plaque + Thunderbird sign, pediment pilasters, groups of four elongated windows flanking portal, south four garage doors + drill hall o Model: 1. Massing: footprint-rooted 42.2×37.6 m block on footprint axes (u at 179.3°, front at -v), roof form per evidence (armory_h). 2. Openings/features: bay rhythm (8 front / 6 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in s Match: score 90.0, dist 0.0 m, area 1538.9 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint area 1538.9m2 extents 42.2x37.6m, margin 90. Anchor = footprint ring vertex-mean (-96.39577206, 36.41700761), never the NRHP point (-96.39563202399995, 36.41695683800003). Identity: identity ok. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
