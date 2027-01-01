---
nrhp_ref: '80003257'
name: Carnegie Library
state: oklahoma
county: canadian
city: El Reno
address: 215 E. Wade St.
gers_id: 3a86e1cb-8a38-489e-b7a0-57e6a3367082
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.95191136
lat: 35.53166926
eave_height_m: 8.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003257
sculpt: sculpt.py
anchor:
  lon: -97.95191136
  lat: 35.53166926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000054c851deb7c58c06e1c0cd011c441403881e9b4ee7c58c0865edacb11c4414044a2d0b2ee7c58c0655820d50bc441405d46fb69ed7c58c08fd7cdd60bc4414027a6666aed7c58c0dcb694980cc44140ecec759cec7c58c071766b990cc44140228d0a9cec7c58c0fa8dc0690bc441405e0ab4e0ea7c58c0240d6e6b0bc441403bad365ae97c58c04e8c1b6d0bc441402f8c4f5ce97c58c0ce2a7d3210c44140708cae1ceb7c58c0a4abcf3010c44140054c851deb7c58c06e1c0cd011c44140
  bbox:
  - -97.9520695
  - 35.5315983
  - -97.9517427
  - 35.5317936
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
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

# 80003257 — Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed (interior/1960 addition). Carnegie Library: 2-storey cream brick, classic pedimented portico 4 massive Ionic columns facing Wade, white stone cornices/panels, raised entry stairs; 1960 archives addition W not modelled separately. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `3a86e1cb-8a38-489e-b7a0-57e6a3367082` v4, rescued Overture candidate (matches file had none/wrong point), area 556.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
matches: no candidates. Rescued nearest dist3.2m area556 h7.23; identity confident by size/height. Anchor = footprint ring vertex-mean (-97.95191136, 35.53166926), never the NRHP point [-97.95175567099994, 35.531566198000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.3×22.0 m block on footprint PCA axes (u at 13.9°), hip roof, 2 storey(s).
2. Openings: 5 front bays, 5 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: portico_tall, steps, band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 8.5 m / total 10.5 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("rescued candidate, footprint includes addition") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003257 Carnegie Library
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: rescued candidate, footprint includes addition
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed (interior/1960 addition). Carnegie Library: 2-storey cream brick, classic pedimented portico 4 massive Ionic columns facing Wade, white stone cornices/panels, raised entry stairs; 1960 archives addition W not modelled separately. Model: 1. Massing: footprint-rooted 25.3×22.0 m block on footprint PCA axes (u at 13.9°), hip roof, 2 storey(s). 2. Openings: 5 front bays, 5 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: portico_tall, steps, band; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 556.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. matches: no candidates. Rescued nearest dist3.2m area556 h7.23; identity confident by size/height. Anchor = footprint ring vertex-mean (-97.95191136, 35.53166926), neve Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: rescued candidate, footprint includes addition
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
