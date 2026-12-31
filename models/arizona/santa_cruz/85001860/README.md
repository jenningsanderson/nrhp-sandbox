---
nrhp_ref: '85001860'
name: Las Dos Naciones Cigar Factory
state: arizona
county: santa_cruz
city: Nogales
address: 331 Morley
gers_id: a3e51db2-11a3-435b-a33f-077c3a8721d2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93894563
lat: 31.33551962
eave_height_m: 4.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001860
sculpt: sculpt.py
anchor:
  lon: -110.93894563
  lat: 31.33551962
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000d6a9f23d23bc5bc09ba9108fc4553f4008292e7d1ebc5bc0e36c3a02b8553f40bcc568c21bbc5bc021bdf26aca553f405ec6038019bc5bc0bc1468c1d5553f405ee0a8cb18bc5bc0d470db08d5553f4065bdbd1017bc5bc0966e5c10db553f40c3013e8919bc5bc057804af0e1553f40cab040aa17bc5bc0ee26f8a6e9553f40369b7dd415bc5bc096dc723ff1553f40d811e22513bc5bc0db3f0576eb553f402a74b91c0abc5bc03ca06cca15563f401cfc0e8f0ebc5bc09b9141ee22563f40280cca341abc5bc0c86c7f1dee553f40d6a9f23d23bc5bc09ba9108fc4553f40
  bbox:
  - -110.939651
  - 31.334839
  - -110.9381172
  - 31.3364705
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 85001860 — Las Dos Naciones Cigar Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text inventory form (OCR-poor) + Photos PDF photo viewed. Las Dos Naciones Cigar Factory, brick/stucco Neo-Colonial commercial, hip/gable roof metal, central aluminum storefront door flanked by fixed windows and garage door (storefront bay modified), double-hung wood windows rear split-level; photo shows gable front to Morley with small gable window, display window, entry, roll-up garage door, Correo Federal signage (lettering not modelled).

## Match decision

Chosen GERS `a3e51db2-11a3-435b-a33f-077c3a8721d2` v1, score 90.0, dist 0.0 m,
area 5962.5 m², sources OpenStreetMap. Score90.0 point-in-footprint but area5962.5m2 is merged city block (also courthouse alt candidate, not chosen there); documented ~105ft-wide factory block modelled along Morley front edge at NRHP point, gable front on modelled front wall, openings there and on side walls only.
Anchor = footprint ring vertex-mean (-110.93894563, 31.33551962), never the NRHP point
(-110.93872814199995, 31.335769525000046).

## Model / stages / palette / heights

1. Massing: factory block within merged footprint, gable roof ridge to front.
2. Openings/features: display window, central entry, garage door, gable window on front wall; side windows.
3. Refinement: sign band, cornice band, rear split-level mass.
5. Fix round (stage-5): documented ~105 ft factory block delineated by end pilasters within merged city-block footprint; rear split-level windows added, roll-up door panel lines and stucco/brick front distinction added; unevidenced chimney removed. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-52,-20] v[-6,14] m, u at -126.3°),
not on the full footprint bounding box. Heights eave 4.8 m / total 6.8 m:
Eave 4.8m, gable total 6.8m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001860 (independent, az2-0 Santa Cruz)

Scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: merged 5962.5m2 city-block footprint with the factory block placed by NRHP point along the front edge
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001860.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Gable front, small gable window, display window, central entry, roll-up garage door, sign band and rear split-level shed match the Correo Federal photo. Brick/stucco distinction is weak, rear double-hung windows sparse, chimney not clearly evidenced, lettering omitted. Detail check: front openings regular; no invented dormers.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: merged 5962.5m2 city-block footprint with the factory block placed by NRHP point along the front edge
footprintProblem: merged

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

End pilasters delineate the ~105ft factory block; rear split-level windows, roll-up panel lines, stucco/brick distinction and chimney removal improve stage-3. Gable front, display window, entry, garage door and sign band match photo; lettering omitted.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
