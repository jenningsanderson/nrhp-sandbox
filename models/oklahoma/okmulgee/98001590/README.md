---
nrhp_ref: '98001590'
name: Okmulgee Stock Pavilion
state: oklahoma
county: okmulgee
city: Okmulgee
address: Jct. of Lagonda and Okmulgee Sts.
gers_id: af79d2da-c74f-41d9-8183-a964e3dab3ab
overture_version: 4
status: finished
held_reason: null
lon: -95.97481862
lat: 35.63757903
eave_height_m: 7.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001590
sculpt: sculpt.py
anchor:
  lon: -95.97481862
  lat: 35.63757903
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009c9031d266fe57c01b58d81d9cd14140e97294cd66fe57c01b58d81d9cd14140f5aa84dd66fe57c020bea7cd93d14140e66be05861fe57c05b4c22b193d1414057b1f84d61fe57c0e15f048d99d1414033c170ae61fe57c00bdfb18e99d1414039c65fa461fe57c0088552c59ed141408677144262fe57c05b83adc89ed14140fdd8243f62fe57c07ec9213da0d14140bc5f60b161fe57c0c08a9d3aa0d1414027a089b061fe57c0e99381a8a0d1414001b562c966fe57c05a07acc1a0d141409c9031d266fe57c01b58d81d9cd14140
  bbox:
  - -95.9750284
  - 35.6373197
  - -95.974689
  - 35.6377184
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001590 — Okmulgee Stock Pavilion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1941-42 WPA Stock Pavilion: limestone 147x103ft, strongly horizontal, gently domed/built-up roof with raised central clerestory section, 2 ranks of windows, W main entrances, buttress piers, stone chimney SE, flagpole SW, parapet. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `af79d2da-c74f-41d9-8183-a964e3dab3ab` v4, score 90.0, dist 0.0 m, area 1266.2 m², sources ['Microsoft ML Buildings'].
score 90 point-in area1266.2 close to documented 1400m2; identity confident. Anchor = footprint ring vertex-mean (-95.97481862, 35.63757903), never the NRHP point [-95.97486176199999, 35.63751496000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.6×32.8 m block on footprint PCA axes (u at 71.1°), hip roof, 2 storey(s).
2. Openings: 8 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: clerestory, chimney1, flagpole, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 7.5 m / total 9.5 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

## Judge reviews

# Judge — 98001590 Okmulgee Stock Pavilion
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: documented dome, parapet absent/weak in sculpt.py
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1941-42 WPA Stock Pavilion: limestone 147x103ft, strongly horizontal, gently domed/built-up roof with raised central clerestory section, 2 ranks of windows, W main entrances, buttress piers, stone chimney SE, flagpole SW, parapet. Model: 1. Massing: footprint-rooted 38.6×32.8 m block on footprint PCA axes (u at 71.1°), hip roof, 2 storey(s). 2. Openings: 8 front bays, 6 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: clerestory, chimney1, flagpole, steps; wall/roof/accent palette from evidence; lettering not modelle Match: score 90.0, dist 0.0 m, area 1266.2 m², sources ['Microsoft ML Buildings']. score 90 point-in area1266.2 close to documented 1400m2; identity confident. Anchor = footprint ring vertex-mean (-95.97481862, 35.63757903), never the NRHP point [-95.97486176199999, 35.63751496000003]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
