---
nrhp_ref: '85001848'
name: Burton Building
state: arizona
county: santa_cruz
city: Nogales
address: 322--324 Grande
gers_id: 0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; duplicate GERS merged Grand Ave footprint split with 85001852
lon: -110.94007063
lat: 31.3371223
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001848
sculpt: sculpt.py
anchor:
  lon: -110.94007063
  lat: 31.3371223
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000081fee7d525bc5bc05be37d665a563f40bb63b14d2abc5bc01c9947fe60563f4006c4dace2dbc5bc07a2af1ca3f563f40e4277a852abc5bc06b5bde663b563f4081fee7d525bc5bc05be37d665a563f40
  bbox:
  - -110.9402959
  - 31.3368439
  - -110.9398093
  - 31.3374175
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; duplicate GERS merged Grand Ave footprint split with 85001852
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001848 — Burton Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1916 Burton Building, 2-story concrete-brick commercial/hotel, 90x50ft, flat built-up roof, parapet with central raised tablet, paired 1/1 double-hung upper windows, central entry to 2nd-level stairs with transom, two symmetrical storefront bays (one recessed central entry), south bay obscured by wood sheathing in 1984 photo (Money Exchange).

## Match decision

Chosen GERS `0f5e3d23-7ee5-44a1-94f3-5a4bc8f71c9a` v1, score 90.0, dist 0.0 m,
area 1438.4 m², sources OpenStreetMap. Score90.0 point-in-footprint area1438.4m2 but footprint is merged Burton (north, 90ft frontage) + Bowman Hotel 85001852 (south) along Grand Ave; duplicate GERS flagged, only the north 25m half modelled here, openings on that block's walls only. Neighbour 1289.5m2 north rejected.
Anchor = footprint ring vertex-mean (-110.94007063, 31.33712230), never the NRHP point
(-110.93988353199995, 31.337213702000042).

## Model / stages / palette / heights

1. Massing: north-half block of merged footprint, flat roof/parapet.
2. Openings/features: two storefront bays + central stair entry, paired upper windows on front wall.
3. Refinement: raised central parapet tablet, cornice band, sign band (lettering not modelled).
5. Fix round (stage-5): upper singles replaced by four documented paired 1/1 window groups; block resized to documented 90×50 ft (27×15 m) ending exactly at the u=-2 party line shared with Bowman Hotel, seam pilaster marking the merged-footprint split; south-bay sheathing panel added. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-29,-2] v[-3,12] m, u at -110°),
not on the full footprint bounding box. Heights eave 7.6 m / total 8.6 m:
Eave 7.6m two-story, parapet tablet total 8.6m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001848 (independent, az2-0 Santa Cruz)

Scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: merged Burton+Bowman footprint is split by assumption and upper windows are five singles rather than documented paired 1/1 windows
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001848.png) and sculpt.py dimensions/openings; sculpt.py not edited.

North-half 25x15m block, flat parapet, central raised tablet, two storefront bays, central stair entry and sign band match the inventory photo. Concrete-brick colour is generic and south-bay sheathing/Money Exchange signage not modelled. Detail check: storefront rhythm regular; no invented ornament.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: merged Burton+Bowman footprint split at an assumed party line, with merged-centroid anchor
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Four paired 1/1 upper groups, documented 90x50ft block ending at the shared party line, seam pilaster and south sheathing panel fix stage-3 singles. Storefront/sign band/tablet retained; concrete-brick colour generic, signage lettering correctly omitted.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
