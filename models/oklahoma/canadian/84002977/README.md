---
nrhp_ref: '84002977'
name: Yukon Public Library
state: oklahoma
county: canadian
city: Yukon
address: 512 Elm St.
gers_id: f5c709b3-dee6-4b1d-ae18-686d5d1e879b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held (near-tie candidates)
lon: -97.75112703
lat: 35.5065821
eave_height_m: 4.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002977
sculpt: sculpt.py
anchor:
  lon: -97.75112703
  lat: 35.5065821
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006876dd5b117058c045f872fad5c04140d9bbf550117058c0c6f8307bd9c0414014e5773f137058c0d230218bd9c04140f081c245137058c098f0958ad7c04140af1f07ca127058c0af326486d7c04140623da4ce127058c069723106d6c041406876dd5b117058c045f872fad5c04140
  bbox:
  - -97.7511763
  - 35.5065301
  - -97.7510569
  - 35.5066389
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held (near-tie candidates)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002977 — Yukon Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. Yukon Public Library: rectangular brick 18x34ft, hip roof between projecting end gables, central arched entry with stone surround + plaque, paired windows flanking, rear addition matching brick. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `f5c709b3-dee6-4b1d-ae18-686d5d1e879b` v4, score 36.0, dist 4.0 m, area 112.8 m², sources ['Microsoft ML Buildings'].
two candidates dist4.0/4.5m; chosen 112.8m2 by documented size+addition over 199.5m2, identity_held. Anchor = footprint ring vertex-mean (-97.75112703, 35.5065821), never the NRHP point [-97.75101366099994, 35.50662022000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.7×9.6 m block on footprint PCA axes (u at -65.6°), hip roof, 1 storey(s).
2. Openings: 3 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: arched_entry, steps, parapet_step; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 4.4 m / total 6.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: identity_held (near-tie candidates)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84002977 Yukon Public Library
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held (near-tie candidates)
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. Yukon Public Library: rectangular brick 18x34ft, hip roof between projecting end gables, central arched entry with stone surround + plaque, paired windows flanking, rear addition matching brick. Model: 1. Massing: footprint-rooted 11.7×9.6 m block on footprint PCA axes (u at -65.6°), hip roof, 1 storey(s). 2. Openings: 3 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: arched_entry, steps, parapet_step; wall/roof/accent palette from evidence; lettering not modelled. Match: score 36.0, dist 4.0 m, area 112.8 m², sources ['Microsoft ML Buildings']. two candidates dist4.0/4.5m; chosen 112.8m2 by documented size+addition over 199.5m2, identity_held. Anchor = footprint ring vertex-mean (-97.75112703, 35.5065821), never the NRHP point [-97.75101366099994, 35.50662022000006] Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held (near-tie candidates)
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
