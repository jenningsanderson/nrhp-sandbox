---
nrhp_ref: '77000239'
name: Santa Cruz County Courthouse
state: arizona
county: santa_cruz
city: Nogales
address: Court and Morley Sts.
gers_id: f6bc6d64-8fda-4a96-b109-6d215ab1b788
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93774767
lat: 31.33640099
eave_height_m: 8.6
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000239
sculpt: sculpt.py
anchor:
  lon: -110.93774767
  lat: 31.33640099
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000f97e0f0302bc5bc04146408523563f402e02637d03bc5bc0bc276ac427563f40ce24a07804bc5bc09aa5aec623563f40566133c005bc5bc0ec4fe27327563f4073d0ca6207bc5bc0b421ffcc20563f40dfa0624106bc5bc0f7c0d88c1d563f4044f0092307bc5bc0168acff819563f401b49827005bc5bc0fbf8951815563f409368137104bc5bc0e7f1c52819563f40e17ec00303bc5bc02b7d321015563f408293c89901bc5bc0ec1e8fcf1a563f403b408b0002bc5bc0928bd6f61b563f40b2d2495b01bc5bc0af3ced951e563f40ab26e37302bc5bc0d1aa3bbb21563f40f97e0f0302bc5bc04146408523563f40
  bbox:
  - -110.9379508
  - 31.3362589
  - -110.9375828
  - 31.3365443
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000239 — Santa Cruz County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text (OCR-poor) + Photos incl. 1967 front view looking ENE and interior stair/dome viewed. 1903-04 Trost & Rust stone courthouse, 2 stories, central pedimented portico on four columns, domed cupola with finial/statue, arched upper windows, rusticated stone walls, corner urns/pinnacles, raised on terraced hill. Overture name 'Historic 1904 Courthouse'.

## Match decision

Chosen GERS `f6bc6d64-8fda-4a96-b109-6d215ab1b788` v2, score 38.4, dist 15.1 m,
area 698.6 m², sources OpenStreetMap, Microsoft ML Buildings. Score38.4 dist15.1m area698.6m2 name-sim 0.54 'Historic 1904 Courthouse', margin 18.2 over merged 5962m2 block explicitly rejected; cross-shaped outline matches portico+wing plan.
Anchor = footprint ring vertex-mean (-110.93774767, 31.33640099), never the NRHP point
(-110.93809695699997, 31.33649103600004).

## Model / stages / palette / heights

1. Massing: central block + side wings + front portico, hipped roofs, dome drum/cone.
2. Openings/features: arched windows on wing fronts/sides and central block, portico entry.
3. Refinement: portico columns/pediment, cornice band, corner urns, dome finial.
5. Fix round (stage-5): stepped-slab portico stack replaced by attached triangular pediment prism tied back to the main block (v=10–14.3) with cornice; grey cone replaced by stacked-ring dome cupola with finial base; terraced front steps/terraces added. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-8,4] v[-17,10] m, u at -39.9°),
not on the full footprint bounding box. Heights eave 8.6 m / total 13.0 m:
Total 13.0m matches Overture height 13.04m (dome); eave 8.6m two-story photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 77000239 (independent, az2-0 Santa Cruz)

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: central portico is a detached stepped-slab stack on columns rather than an attached triangular pediment, and the cupola is a grey cone rather than a dome
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-77000239.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Arched window rhythm, stone colour, wings and corner urns (as chimney blocks) are present, but modelled extent exceeds the cross-shaped footprint, terraced setting is absent, and finial/statue is only a thin post. Detail check: dome silhouette and pediment are the key failures; windows remain regular.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: modelled portico/terraces still extend beyond the cross-shaped footprint and the stacked-ring cupola reads as a flat disc rather than a domed cupola with finial/statue
footprintProblem: too-big

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Attached triangular pediment and terraces fix the detached stepped stack; arched rhythm, stone colour, wings and corner urns retained. Dome silhouette and portico attachment remain weak in render; windows regular, no spire/statue confusion beyond thin finial.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
