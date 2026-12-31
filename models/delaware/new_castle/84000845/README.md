---
nrhp_ref: '84000845'
name: Mount Lebanon Methodist Episcopal Church
state: delaware
county: new_castle
city: Wilmington
address: 850 Mount Lebanon Rd.
gers_id: 9e340532-b6ef-43fa-b68b-3a54697e4578
overture_version: 2
status: finished
lon: -75.56786104
lat: 39.79855665
eave_height_m: 4.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000845.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000845.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000845
anchor:
  lon: -75.56786104
  lat: 39.79855665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c66b5ed559e452c09c4d470037e64340627b777558e452c0513239b533e64340c72c7b1258e452c03375b22f34e64340f726e19d57e452c098405b1833e6434051195af855e452c05046a68d34e64340cedb7d3356e452c0623bce2335e643403a950c0055e452c0f093597336e64340b534b74258e452c0e6e0e35d3fe6434055de8e705ae452c0a56d57433de6434026d6f37f58e452c05a2a6f4738e64340c66b5ed559e452c09c4d470037e64340
  bbox:
  - -75.56802
  - 39.7984343
  - -75.567688
  - 39.7988088
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000845 — Mount Lebanon Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1834 stone (Brandywine Granite) one-story 40x60 ft centre-aisle church, gable roof, stuccoed 1873 when pitch raised 6:12 to 9:12, frame German-siding vestibule with pointed-arch doors/lancets, 1934 stained lancets + square bell enclosure with pyramidal roof on ridge above entrance; three bays across facade, five along length, all windows pointed lancets; 1952 two-story frame/stucco fellowship hall behind, joined by one-story connector (Photos 1-3).

## Match decision

Top candidate 'Mount Lebanon United Methodist Church', score 80.9, dist 3.6 m; footprint 595 m2 includes church+connector+fellowship hall, modelled as such. Chosen GERS 9e340532-b6ef-43fa-b68b-3a54697e4578 v2, score 80.9,
dist 3.6 m, area 595.1 m2, Overture name "Mount Lebanon United Methodist Church",
height None, evidence ['dist 3.6m', "name-sim 0.78 'Mount Lebanon United Methodist Church'", 'road-name in building name']. NRHP point [-75.56802122099998, 39.79854075800006]
(never the anchor). Anchor = footprint ring vertex-mean (-75.56786104, 39.79855665), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands and
   documented features; lettering/relief not modelled.

Heights: eave 4.6 m, total 11.2 m. Church eave 4.6 m; 9:12 roof (1873, raised from 6:12) over 12.2 m width gives ridge ~9.2 m; bell enclosure to 11.2 m. Fellowship hall eave 6.5/ridge 9.0 m (Photo 2).
Uncertainties: Hall plan regularised from footprint/Photo 2; stucco colour pale per photos; cemetery not modelled.

5. Stage-5 fix (judge largest discrepancy): fellowship hall made subordinate — narrowed 18 m to 11 m wide, shortened, eave 6.5→5.6 m / ridge 9.0→7.4 m (well below church 9.2 m ridge), and replaced invented regular fenestration on all faces with sparse small windows/door as in Photo 2. Render checked: hall sits behind/below church, church dominates. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 84000845 Mount Lebanon Methodist Episcopal Church (separate critical judge NJ25, did not sculpt)

Final scores: 3.0/3.5/3.5/4.0/3.0 = 3.40
Verdict: HELD
Largest discrepancy: 1952 fellowship hall is an oversized generic barn-like block that dominates the small 1834 church, with invented regular fenestration on all faces.
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Materials judged on sculpt WALL palette/texture (renderer ignores wall texture and shows beige).

Justification: Massing/roof: church steep 9:12 gable, dark vestibule, connector and hall sequence correct, but hall width/roof bulk overwhelm the 40x60 ft church in Photos 1-2. Openings/bays: five lancets per side, facade side bays and pointed vestibule door/window correct; hall windows generic. Features: square bell enclosure with pyramidal cap, vestibule and side chimney present. Materials/color: pale stucco palette/texture, dark vestibule accent and grey roof match photos. Footprint fit: footprint includes church+connector+hall as modelled, but hall plan is regularised/inflated within it.

Identity: Correct building; named Mount Lebanon church footprint including later hall.

## Re-judge NR21 (separate judge, did not sculpt/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.50
Verdict: PASS
Largest discrepancy: 1952 fellowship hall is still a plain, broad regularised block (11 m wide, invented sparse window positions) that leaves part of the combined footprint unmodelled, though it no longer dominates.
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Materials judged on sculpt palette/texture (WALL pale stucco [0.82,0.78,0.7], TEXTURE=stucco, grey roof, dark vestibule accent; renderer shows beige). Stage-5 fix verified vs stage-3 render and Photos 1-3: hall narrowed/shortened, eave 5.6 m/ridge 7.4 m well below the church 9.2 m ridge, generic all-face fenestration replaced with sparse small windows/door; church (40x60 ft, steep 9:12 gable, five lancets/side, dark vestibule, square bell enclosure with pyramidal cap, side chimney) now dominates with no regression. Footprint fit stays 3.0 for the regularised hall plan within the church+connector+hall footprint; identity correct (named Mount Lebanon church).
