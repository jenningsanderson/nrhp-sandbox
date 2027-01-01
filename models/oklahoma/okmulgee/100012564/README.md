---
nrhp_ref: '100012564'
name: First Presbyterian Church
state: oklahoma
county: okmulgee
city: Henryetta
address: 412 West Division Street
gers_id: e4e1d4c9-bcbc-4a93-83f8-c79b72fccd85
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.98671995
lat: 35.44226221
eave_height_m: 5.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012564
sculpt: sculpt.py
anchor:
  lon: -95.98671995
  lat: 35.44226221
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000070b0373124ff57c019fe7854a1b84140abbf14d426ff57c03c783760a1b84140b1db0cdc26ff57c0862238899cb841400ff27a3029ff57c0801d49939cb84140742db53929ff57c0dc1ece0d97b841406a32e36d25ff57c0d1e6ddfd96b84140f9d5c16625ff57c01c446b459bb841406aab483b24ff57c09fc662409bb8414070b0373124ff57c019fe7854a1b84140
  bbox:
  - -95.9868912
  - 35.4421079
  - -95.986584
  - 35.4424248
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012564 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized; OHS 2026: 1916 Gothic Revival auditorium-plan church by J.O. Parr. Footprint named Stonefell Chapel in Overture. Steep gable, arched/gothic windows, corner tower inferred from style, flagged. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `e4e1d4c9-bcbc-4a93-83f8-c79b72fccd85` v2, score 90.0, dist 0.0 m, area 656.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 90 point-in-footprint, margin 62.8; Overture name Stonefell Chapel = same church, renamed. Anchor = footprint ring vertex-mean (-95.98671995, 35.44226221), never the NRHP point [-95.98672799999997, 35.44225000000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.5×20.2 m block on footprint PCA axes (u at 62.9°), gable_v roof, 1 storey(s).
2. Openings: 3 front bays, 5 side bays per floor, gothic openings per evidence/photo rhythm.
3. Features/materials: tower_corner, cross_front, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 5.5 m / total 9.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100012564 First Presbyterian Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: no cache-ok5 entry nomination not-digitized/substitute evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS PDFs not digitized; OHS 2026: 1916 Gothic Revival auditorium-plan church by J.O. Parr. Footprint named Stonefell Chapel in Overture. Steep gable, arched/gothic windows, corner tower inferred from style, flagged. Model: 1. Massing: footprint-rooted 32.5×20.2 m block on footprint PCA axes (u at 62.9°), gable_v roof, 1 storey(s). 2. Openings: 3 front bays, 5 side bays per floor, gothic openings per evidence/photo rhythm. 3. Features/materials: tower_corner, cross_front, steps; wall/roof/accent palette from evidence; lettering not modell Match: score 90.0, dist 0.0 m, area 656.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in-footprint, margin 62.8; Overture name Stonefell Chapel = same church, renamed. Anchor = footprint ring vertex-mean (-95.98671995, 35.44226221), never the NRHP point [-95.98672799999997, 35.4 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
