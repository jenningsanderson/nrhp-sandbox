---
nrhp_ref: 86003362
name: Queensbury Mill
state: new-hampshire
county: strafford
city: Somersworth
address: 1 Market St.
gers_id: af17eec3-583e-46ca-a4ae-5f6c46d7751c
overture_version: 2
status: finished
lon: -70.86561334000001
lat: 43.26529211
eave_height_m: 12.2
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003362
sculpt: sculpt.py
anchor:
  lon: -70.86561334000001
  lat: 43.26529211
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b916d28668b751c000112c58f4a14540e749e3616bb751c085718115f1a14540fa6184f068b751c04bf5ae8beca145403a3fc57160b751c0a05edf3df6a14540158e209562b751c044639236faa14540df15664664b751c0d4997b48f8a14540e48d829664b751c0bc0ff6dcf8a145404eaeced666b751c0ed574b4bf6a145405a457f6866b751c07cfec57df5a14540b98c9b1a68b751c07775d88ef3a14540b916d28668b751c000112c58f4a14540
  bbox:
  - -70.8659291
  - 43.2650313
  - -70.8652615
  - 43.2654484
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 09e7c0fa-a9ec-40b9-84c7-bf1cfb5ec4d7
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003362 — Queensbury Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1884/1892 four-story mill, 171ft long E-W: three white clapboard stories over brick basement/foundation (exposed E, arcuated basement windows), low gable factory roof extended eaves/frieze, corner boards, uniform 6/6 sash; east end six bays + small square gable vent + basement doors with hip hood; north 21 bays, rectangular stair tower projecting mid-north rising ~8ft above cornice, flat roof (shortened), paired 4/4 tower sash, loading bays/dock east of tower; west 1892 ell projects north, triple+single windows, two gable vents; tall tapering square brick chimney near middle of south wall. Photos 1 (E+SE, chimney) and 3 (E+NW, tower/ell) viewed.

## Match decision

Chosen GERS `af17eec3-583e-46ca-a4ae-5f6c46d7751c` v2, score 115.0, dist 0.0 m,
area 971.0 m², sources OpenStreetMap, Microsoft ML Buildings. confident: score 115.0, point-in-footprint, name-sim 1.00 'Queensbury Mill', area 971.0m2, 53.4m long vs 171ft=52.1m nomination.
Anchor = footprint ring vertex-mean (-70.86561334000001, 43.26529211), never the NRHP point
(-70.86568549499998, 43.26509420200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 37.9°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, dormers, porch/steps, discs/turrets
   as documented; lettering not modelled.

Eave 12.2m/total 14.0m: brick basement + three clapboard stories + low gable from photos; Overture height 9.99m is below eave estimate (sloping site), not used directly. Tower cap 14.6m (~8ft above cornice). Gaps/inference are flagged in the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 86003362 Queensbury Mill
Judge agent: separate judge
Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: North stair tower is 8 m wide and chimney rises to 20 m vs stated total 14 m; narrow tower and fix chimney/total height.
footprintProblem: none
Four-storey mill length matches 171 ft, with brick basement, white clapboard upper stories and low gable.
North 21-bay rhythm (tower zone skipped), east six bays/basement arches and gable vent are convincing.
West ell, loading dock and tall south chimney are represented.
Massing is distorted by oversized stair tower; silhouette otherwise mill-like.
