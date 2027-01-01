---
nrhp_ref: '85002790'
name: Canadian County Jail
state: oklahoma
county: canadian
city: El Reno
address: 300 S. Evans
gers_id: 9d320647-7546-4908-96f4-e448f93b99ac
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, modern complex footprint rejected
lon: -97.9558518
lat: 35.53517172
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002790
sculpt: sculpt.py
anchor:
  lon: -97.9558518
  lat: 35.53517172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000dd02aed02c7d58c072be7dc27ec441407f5f6dd62a7d58c090053bb47ec441401a2433cd2a7d58c01106f93482c4414078c773c72c7d58c0f3be3b4382c441404e48c6c52c7d58c01cf631d582c441406b894b442e7d58c0abb019e082c44140596375502e7d58c04282983a7ec441403c22f0d12c7d58c0b4c7b02f7ec44140dd02aed02c7d58c072be7dc27ec44140
  bbox:
  - -97.9559518
  - 35.5351009
  - -97.9557374
  - 35.535244
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, modern complex footprint rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002790 — Canadian County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. Canadian County Jail by Solomon Layton: 2-storey banded stone/brick, stone water table, hipped tile roof with raised central section, pedimented central entry, tall wood windows with bars, brick chimney; sheriff residence/jail combined form. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `9d320647-7546-4908-96f4-e448f93b99ac` v4, rescued Overture candidate (matches file had none/wrong point), area 258.7 m², sources ['Microsoft ML Buildings'].
matches candidate 2428m2 = modern jail complex rejected merged; rescued 259m2 19x16m dist16.5m SW by size/form, identity_held. Anchor = footprint ring vertex-mean (-97.9558518, 35.53517172), never the NRHP point [-97.95562239099996, 35.53534141000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5×17.8 m block on footprint PCA axes (u at 89.3°), hip roof, 2 storey(s).
2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: portico_pavilion, chimney1, steps, band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 7.2 m / total 9.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: identity_held, modern complex footprint rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 85002790 Canadian County Jail
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held, modern complex footprint rejected
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. Canadian County Jail by Solomon Layton: 2-storey banded stone/brick, stone water table, hipped tile roof with raised central section, pedimented central entry, tall wood windows with bars, brick chimney; sheriff residence/jail combined form. Model: 1. Massing: footprint-rooted 14.5×17.8 m block on footprint PCA axes (u at 89.3°), hip roof, 2 storey(s). 2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: portico_pavilion, chimney1, steps, band; wall/roof/accent palette from evidence; lettering not model Match: rescued Overture candidate (matches file had none/wrong point), area 258.7 m², sources ['Microsoft ML Buildings']. matches candidate 2428m2 = modern jail complex rejected merged; rescued 259m2 19x16m dist16.5m SW by size/form, identity_held. Anchor = footprint ring vertex-mean (-97.9558518, 35.53517 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held, modern complex footprint rejected
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
