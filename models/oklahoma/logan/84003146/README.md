---
nrhp_ref: '84003146'
name: Oklahoma State Bank Building
state: oklahoma
county: logan
city: Mulhall
address: Baty and Main Sts.
gers_id: 807f3f68-566c-4905-a66f-42e4f87b5463
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held: assumptive nearest 9.9m score
  30.1 at Baty/Main corner, size fits two-story bank; awaiting independent judge'
lon: -97.40727
lat: 36.065063
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003146
sculpt: sculpt.py
anchor:
  lon: -97.40727
  lat: 36.065063
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d4ea50f20f5a58c0632827da5508424039094a76115a58c0632827da5508424039094a76115a58c05f494d1652084240d4ea50f20f5a58c05f494d1652084240d4ea50f20f5a58c0632827da55084240
  bbox:
  - -97.407316
  - 36.065005
  - -97.407223
  - 36.06512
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
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held: assumptive nearest 9.9m
    score 30.1 at Baty/Main corner, size fits two-story bank; awaiting independent
    judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003146 — Oklahoma State Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: 1908 two-story Richardsonian Romanesque bank, coursed ashlar native sandstone east/south, random ashlar north/west, cutaway SE corner entry double wood door with 1/1 window above, round arches frame all openings, sandstone pilasters corners/entry, water tables, lug sills, two interior chimneys near west wall, east wall four arched windows each floor in photo. Photo viewed.

## Match decision

Chosen GERS `807f3f68-566c-4905-a66f-42e4f87b5463` v1, score 30.1, dist 9.9 m,
area 106 m², sources OpenStreetMap, evidence ['dist 9.9m'].
identity_held: assumptive nearest 9.9m score 30.1 at Baty/Main corner, size fits two-story bank. Anchor = footprint ring vertex-mean (-97.407270, 36.065063), never the NRHP point
(-97.40742601499994, 36.065030636000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×8.3 m block at frame centre (0.0, 0.0), u at 90°,
   front S, roof flat, eave 7.6 m / total 8.2 m.
2. Openings: 4 front bays, 2 side bays, floors [0, 3.8], window (0.9, 1.9) m
   kind arch, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.62, 0.44, 0.32, 1] roof [0.25, 0.24, 0.23, 1] accent [0.88, 0.82, 0.7, 1],
   texture ashlar.

Gaps/inference: cutaway corner simplified to steps/door position; flat roof inferred. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held: assumptive nearest 9.9m score 30.1 at Baty/Main corner, size fits two-story bank; awaiting independent judge'") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003146 Oklahoma State Bank Building
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: assumptive nearest 9.9m score 30.1 at Baty/Main corner, size fits two-story bank; awaiting independent judge'
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: 1908 two-story Richardsonian Romanesque bank, coursed ashlar native sandstone east/south, random ashlar north/west, cutaway SE corner entry double wood door with 1/1 window above, round arches frame all openings, sandstone pilasters corners/entry, water tables, lug sills, two interior chimneys near west wall, east wall four arched windows each floor in photo. Photo viewed. Model: 1. Massing: footprint-rooted 12.7×8.3 m block at frame centre (0.0, 0.0), u at 90°, front S, roof flat, eave 7.6 m / total 8.2 m. 2. Openings: 4 front bays, 2 side bays, floors [0, 3.8], window (0.9, 1.9) m kind arch, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sc Match: score 30.1, dist 9.9 m, area 106 m², sources OpenStreetMap, evidence ['dist 9.9m']. identity_held: assumptive nearest 9.9m score 30.1 at Baty/Main corner, size fits two-story bank. Anchor = footprint ring vertex-mean (-97.407270, 36.065063), never the NRHP point (-97.40742601499994, 36.0650306360000 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: assumptive nearest 9.9m score 30.1 at Baty/Main corner, size fits two-story bank; awaiting independent judge'
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
