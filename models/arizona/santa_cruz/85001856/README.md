---
nrhp_ref: '85001856'
name: House at 220 Walnut Street
state: arizona
county: santa_cruz
city: Nogales
address: 220 Walnut St.
gers_id: 6249d17f-6aa9-44bc-b4cb-9fb5c9b4729e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.94247095
lat: 31.33917965
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001856.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001856.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001856
sculpt: sculpt.py
anchor:
  lon: -110.94247095
  lat: 31.33917965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000072bd12ed4fbc5bc014de2fb0d8563f408910b28751bc5bc048a30227db563f409a1947f652bc5bc0e9915044d0563f4083c6a75b51bc5bc0b4cc7dcdcd563f4072bd12ed4fbc5bc014de2fb0d8563f40
  bbox:
  - -110.9425636
  - 31.3390778
  - -110.9423783
  - 31.3392815
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001856 — House at 220 Walnut Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text inventory form + Photos PDF photo viewed. 1901-09 house at 220 Walnut, 1-story 45x30ft adobe stucco Indigenous style, hip roof corrugated sheet steel, box cornice, central entry French doors, entrance porch with tiled curvilinear parapet and urn-shaped piers (added 1917-30), fan-trowelled stucco, inset ceramic/glazed tile, 1/1 double-hung with 10-light sidelights, steel casements; photo shows low hip roof, folk-art facade treatment.

## Match decision

Chosen GERS `6249d17f-6aa9-44bc-b4cb-9fb5c9b4729e` v1, score 38.3, dist 1.7 m,
area 205.4 m², sources OpenStreetMap. identity_held near-tie: chosen 6249d17f score38.3 dist1.7m area205.4m2 over twin 7fd53204 score36.9 dist3.1m area205.7m2 immediately east (neighbour); footprint larger than 45x30ft=125m2 core incl. porch/additions, modelled as full block with porch, openings on its walls only.
Anchor = footprint ring vertex-mean (-110.94247095, 31.33917965), never the NRHP point
(-110.94240524199995, 31.339154737000058).

## Model / stages / palette / heights

1. Massing: adobe stucco block, hip corrugated-steel roof.
2. Openings/features: central French-door entry, sidelight windows front, side windows.
3. Refinement: curvilinear-parapet entry porch with urn piers, tile discs, box cornice.
5. Fix round (stage-5): 20.2 m block rebuilt to documented 45×30 ft core (13.7×9.1 m; twin-footprint identity remains near-tied, flagged); porch parapet given curvilinear profile with tile discs/urn piers retained; unevidenced chimney removed. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-6.85,6.85] v[-4.55,4.55] m, u at 65.6°),
not on the full footprint bounding box. Heights eave 3.6 m / total 5.6 m:
Eave 3.6m one-story, hip total 5.6m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001856 (independent, az2-0 Santa Cruz)

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 20.2m-long block is far longer than the documented 45x30ft house and identity is a near-tied twin footprint
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001856.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Hip corrugated roof, stucco, central French doors, sidelight windows, curvilinear-parapet porch box with urn piers and tile discs are attempted. Folk-art facade/inset tile and fan-trowelled stucco are not legible, side elevations are sparse, and chimney is not clearly evidenced. Detail check: porch discs regular; no signage invented.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: 205.4m2 near-tied twin footprint remains far larger than the documented 45x30ft core and identity is unresolved
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Resized 13.7x9.1m core, curvilinear porch parapet with tile discs/urn piers and chimney removal fix stage-3 elongation. Hip corrugated roof, stucco and French doors retained; folk-art tile/fan-trowelled stucco not legible.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
