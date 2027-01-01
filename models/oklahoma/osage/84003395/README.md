---
nrhp_ref: '84003395'
name: Osage County Courthouse
state: oklahoma
county: osage
city: Pawhuska
address: 6th and Grandview Sts.
gers_id: 1445c393-7f0c-43f4-9339-614d0f380df3
overture_version: 2
status: finished
held_reason: null
lon: -96.34107846
lat: 36.66479218
eave_height_m: 12.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003395.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003395.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003395
sculpt: sculpt.py
anchor:
  lon: -96.34107846
  lat: 36.66479218
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005fed28ced11558c01129bcba19554240d4c6c7ddd61558c08d2ac3b81b5542402607a2ddd71558c0196e652e15554240b22d03ced21558c09d6c5e30135542405fed28ced11558c01129bcba19554240
  bbox:
  - -96.3413004
  - 36.6646481
  - -96.3409305
  - 36.6649085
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

# 84003395 — Osage County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Osage County Courthouse Neo-Classical Revival concrete slabs like faced stone, steep hill long concrete stairs with post lamps, pedimented portico two pairs fluted Corinthian columns modillions, pilasters flanking doorway, large paired window with sidelights/toplight above front door, attic story above metal frieze/projecting cornice, flat roof, 1/1 wood sash, stepped facades.

## Match decision

Chosen GERS `1445c393-7f0c-43f4-9339-614d0f380df3` v2, score 47.5, dist 17.5 m,
area 645.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 47.5 dist 17.5m area 645.2m2 name-sim 1.00 'Osage County Courthouse' extents 28.5x22.7m, margin 32.7.
Anchor = footprint ring vertex-mean (-96.34107846, 36.66479218), never the NRHP point
(-96.34143358299997, 36.66459239500006). Identity: identity ok (named).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.5×22.7 m block on footprint axes
   (u at 166.3°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (7 front / 5 side bays,
   3 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.78, 0.74, 0.66, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture ashlar.
Heights eave 12.0 m / total 13.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 84003395 Osage County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Osage County Courthouse Neo-Classical Revival concrete slabs like faced stone, steep hill long concrete stairs with post lamps, pedimented portico two pairs fluted Corinthian columns modillions, pilasters flanking doorway, large paired window with sidelights/toplight above front door, attic story above metal frieze/projecting cornice, flat roof, 1/1 wood sash, stepped facades. Model: 1. Massing: footprint-rooted 28.5×22.7 m block on footprint axes (u at 166.3°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (7 front / 5 side bays, 3 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculp Match: score 47.5, dist 17.5 m, area 645.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 47.5 dist 17.5m area 645.2m2 name-sim 1.00 'Osage County Courthouse' extents 28.5x22.7m, margin 32.7. Anchor = footprint ring vertex-mean (-96.34107846, 36.66479218), never the NRHP point (-96.34143358 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
