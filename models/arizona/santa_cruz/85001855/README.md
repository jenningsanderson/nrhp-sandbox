---
nrhp_ref: '85001855'
name: Marsh, George B., Building
state: arizona
county: santa_cruz
city: Nogales
address: 213--225 Grand
gers_id: d8b6de9c-81be-477e-9bd8-f6c8a2195f3c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.94039715
lat: 31.3355449
eave_height_m: 7.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001855.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001855.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001855
sculpt: sculpt.py
anchor:
  lon: -110.94039715
  lat: 31.3355449
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e909f0822dbc5bc07469b23511563f406297f26b35bc5bc093ac1e8bc8553f40f8a4b84f33bc5bc0bb5e9a22c0553f40273a819f27bc5bc0fae6a331ff553f40e909f0822dbc5bc07469b23511563f40
  bbox:
  - -110.9407606
  - 31.334963
  - -110.9399184
  - 31.3362001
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001855 — Marsh, George B., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text inventory form + Photos PDF photo viewed. 1905-14 George B. Marsh Building, 2-story 200x70ft fired-brick commercial, flat built-up roof parapet, paired 2/2 double-hung upper windows, entry at north bay to 2nd level, various recessed storefront bays with display windows, photo shows long Grand Ave facade ~10 upper bays, Carlos Cota Furniture signage (lettering not modelled).

## Match decision

Chosen GERS `d8b6de9c-81be-477e-9bd8-f6c8a2195f3c` v1, score 90.0, dist 0.0 m,
area 3924.0 m², sources OpenStreetMap. Score90.0 point-in-footprint but area3924.0m2 is a merged city-block trapezoid, 3x documented 200x70ft=1301m2; documented block modelled along front (Grand Ave) edge centred on NRHP point, openings on that block's front wall only, remainder of merged footprint not modelled.
Anchor = footprint ring vertex-mean (-110.94039715, 31.33554490), never the NRHP point
(-110.94014730399999, 31.335679970000058).

## Model / stages / palette / heights

1. Massing: documented 61x20.5m block within merged footprint, flat roof/parapet.
2. Openings/features: storefront bays and paired upper windows along front wall, north-bay entry.
3. Refinement: parapet/cornice band, sign band, pilaster strips.
5. Fix round (stage-5): documented 200×70 ft block (61×20.5 m, already modelled along front edge of merged footprint) delineated by end piers; upper singles replaced by paired 2/2 windows in ten bays; projecting storefront piers give recessed bay depth. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-55,6] v[-5,15.5] m, u at -122.5°),
not on the full footprint bounding box. Heights eave 7.8 m / total 8.4 m:
Eave 7.8m two-story, parapet total 8.4m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001855 (independent, az2-0 Santa Cruz)

Scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: merged 3924m2 city-block footprint is three times the documented 200x70ft building, modelled only along the front edge
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001855.png) and sculpt.py dimensions/openings; sculpt.py not edited.

61m two-storey brick block, flat parapet, six storefront bays, ten upper windows, north entry, sign band and pilasters match the long Grand Ave facade. Upper windows are singles not paired 2/2, recessed storefront depth and Carlos Cota lettering absent. Detail check: bay rhythm regular.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: merged 3924m2 city-block footprint is three times the documented 200x70ft building modelled along its front edge
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Paired 2/2 upper windows in ten bays, end piers delineating the documented block and projecting storefront piers fix stage-3 singles/flat front. Long brick facade, parapet, north entry and sign band match photo; lettering omitted.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
