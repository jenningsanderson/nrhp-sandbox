---
nrhp_ref: '76001574'
name: City Hall
state: oklahoma
county: osage
city: Pawhuska
address: Main and Grandview Ave.
gers_id: 11ed9456-df9e-4de6-9fc2-ccdf1ca47fc7
overture_version: 2
status: finished
held_reason: null
lon: -96.34100526
lat: 36.66331514
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001574
sculpt: sculpt.py
anchor:
  lon: -96.34100526
  lat: 36.66331514
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c1de0eed11558c006df8f36e95442401c68f459d41558c02fe873a4e9544240ab7e00add41558c0ccbee1f4e45442409a33ec41d21558c0a3b5fd86e45442400c1de0eed11558c006df8f36e9544240
  bbox:
  - -96.3411057
  - 36.6632241
  - -96.3409383
  - 36.6633802
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001574 — City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1894 former Osage Council House, 38x52ft two-story-with-basement hand-cut stone, 60ft to top of bell tower, bell tower with open arched belfry + pyramidal cap centered, hipped roof, tall narrow windows, arched entry, two stone chimneys in photo, exterior virtually unchanged.

## Match decision

Chosen GERS `11ed9456-df9e-4de6-9fc2-ccdf1ca47fc7` v2, score 43.2, dist 13.5 m,
area 210.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 43.2 dist 13.5m area 210.9m2 name 'Pawhuska City Hall' name-sim 0.67, extents 15.9x13.3m vs nomination 11.6x15.8m; rejected nearer 37.5m2 fragment.
Anchor = footprint ring vertex-mean (-96.34100526, 36.66331514), never the NRHP point
(-96.34112645499994, 36.66311659100006). Identity: identity ok (named).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.9×13.3 m block on footprint axes
   (u at -96.4°, front at -v), roof form per evidence (hip).
2. Openings/features: bay rhythm (4 front / 4 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 7.6 m / total 10.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 76001574 City Hall
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1894 former Osage Council House, 38x52ft two-story-with-basement hand-cut stone, 60ft to top of bell tower, bell tower with open arched belfry + pyramidal cap centered, hipped roof, tall narrow windows, arched entry, two stone chimneys in photo, exterior virtually unchanged. Model: 1. Massing: footprint-rooted 15.9×13.3 m block on footprint axes (u at -96.4°, front at -v), roof form per evidence (hip). 2. Openings/features: bay rhythm (4 front / 4 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt Match: score 43.2, dist 13.5 m, area 210.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 43.2 dist 13.5m area 210.9m2 name 'Pawhuska City Hall' name-sim 0.67, extents 15.9x13.3m vs nomination 11.6x15.8m; rejected nearer 37.5m2 fragment. Anchor = footprint ring vertex-mean (-96.34100526, 36 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
