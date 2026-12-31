---
nrhp_ref: '85001853'
name: Dunbar, George, House
state: arizona
county: santa_cruz
city: Nogales
address: 118 Sierra
gers_id: e3aa2457-153e-4b22-a0bb-89609518d8bd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93673508
lat: 31.34294375
eave_height_m: 3.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001853.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001853.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001853
sculpt: sculpt.py
anchor:
  lon: -110.93673508
  lat: 31.34294375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002a4e5a5df3bb5bc02381abe1c7573f40d73b9281f2bb5bc01b704c05cb573f40cb733392f3bb5bc013bb1171ce573f405326906df4bb5bc01bcc704dcb573f402a4e5a5df3bb5bc02381abe1c7573f40
  bbox:
  - -110.9367937
  - 31.3428937
  - -110.9366764
  - 31.3429938
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001853 — Dunbar, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text inventory form + Photos PDF photo viewed. c.1918 George Dunbar House, 1-story 45x30ft Bungalow, concrete-brick stucco, gable roof rolled sheathing, exposed rafters, central arched paneled entry door, entry porch on piers (photo: wide porch, low hip/gable roof, cypress row), 1/1 wood double-hung windows.

## Match decision

Chosen GERS `e3aa2457-153e-4b22-a0bb-89609518d8bd` v1, score 39.6, dist 0.4 m,
area 61.4 m², sources Google Open Buildings. identity_held fragmented: chosen e3aa2457 score39.6 dist0.4m area61.4m2 is primary fragment; near-tied fragments e541a602 (38.6m2) and 69b680f7 (47.4m2) listed in FOOTPRINTS, together ~147m2 vs documented 45x30ft=125m2. Larger 429.9m2 L-shaped candidate NW rejected. House block modelled spanning fragment cluster, openings on its walls only.
Anchor = footprint ring vertex-mean (-110.93673508, 31.34294375), never the NRHP point
(-110.93672605799998, 31.342986692000068).

## Model / stages / palette / heights

1. Massing: bungalow block spanning fragment cluster, gable roof, front entry porch.
2. Openings/features: central arched entry, 1/1 windows on front/side walls.
3. Refinement: porch piers/rail, exposed-rafter eave band, chimney.
5. Fix round (stage-5): flat porch slab replaced by wide low hip porch roof over the piers/rail; exposed rafter tails added under front/back eaves. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-3,10] v[-2,7] m, u at 42°),
not on the full footprint bounding box. Heights eave 3.4 m / total 5.2 m:
Eave 3.4m one-story, gable total 5.2m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001853 (independent, az2-0 Santa Cruz)

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: front porch roof is a flat slab rather than the wide low hip/gable porch roof in the photo, on a fragmented footprint cluster
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001853.png) and sculpt.py dimensions/openings; sculpt.py not edited.

13x9m bungalow block matches 45x30ft, gable roof, central arched entry, 1/1 windows, porch piers/rail and stucco colour are right. Exposed rafters are only an eave band and identity rests on near-tied fragments totalling more than the documented area. Detail check: windows regular; chimney plausible but not prominent in photo.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: fragmented near-tied footprint cluster totalling more than the documented 45x30ft area
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Wide low hip porch roof over piers/rail and exposed rafter tails fix the flat slab; gable block, central arched entry, 1/1 windows and stucco match photo. Identity rests on fragments; chimney plausible.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
