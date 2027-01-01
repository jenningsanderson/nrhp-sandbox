---
nrhp_ref: '72001075'
name: Nuyaka Mission
state: oklahoma
county: okmulgee
city: Okmulgee
address: 9 mi. W of Okmulgee
gers_id: 12305096-adcc-4bcd-b0ec-8945563ad333
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held assumptive nearest, footprint
  too-small
lon: -96.163205
lat: 35.6496045
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001075
sculpt: sculpt.py
anchor:
  lon: -96.163205
  lat: 35.6496045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000300e2e1d730a58c07c2aa73d25d3414067b796c9700a58c07c2aa73d25d3414067b796c9700a58c022ab5b3d27d34140300e2e1d730a58c022ab5b3d27d34140300e2e1d730a58c07c2aa73d25d34140
  bbox:
  - -96.163276
  - 35.649574
  - -96.163134
  - 35.649635
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held assumptive nearest, footprint
    too-small
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72001075 — Nuyaka Mission

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed. Nuyaka Mission superintendent's house: plain 2-storey frame, hipped roof, full-width 1-storey porch, 5 bays up with shutters, tall native-stone chimney S end; other mission buildings gone. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `12305096-adcc-4bcd-b0ec-8945563ad333` v4, score 19.6, dist 20.4 m, area 86.6 m², sources ['Microsoft ML Buildings'].
nearest dist20.4m score19.6 area86.6 (13x7m, too narrow for house+porch); assumptive nearest<=25m, identity_held, footprint too-small. Anchor = footprint ring vertex-mean (-96.163205, 35.6496045), never the NRHP point [-96.16305658599998, 35.64980804400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×10.0 m block on footprint PCA axes (u at 0.0°), hip roof, 2 storey(s).
2. Openings: 5 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: porch_wrap, chimney1, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 6.2 m / total 8.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: identity_held assumptive nearest, footprint too-small") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 72001075 Nuyaka Mission
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held assumptive nearest, footprint too-small
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed. Nuyaka Mission superintendent's house: plain 2-storey frame, hipped roof, full-width 1-storey porch, 5 bays up with shutters, tall native-stone chimney S end; other mission buildings gone. Model: 1. Massing: footprint-rooted 13.0×10.0 m block on footprint PCA axes (u at 0.0°), hip roof, 2 storey(s). 2. Openings: 5 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: porch_wrap, chimney1, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: score 19.6, dist 20.4 m, area 86.6 m², sources ['Microsoft ML Buildings']. nearest dist20.4m score19.6 area86.6 (13x7m, too narrow for house+porch); assumptive nearest<=25m, identity_held, footprint too-small. Anchor = footprint ring vertex-mean (-96.163205, 35.6496045), never the NRHP point [-96.16 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held assumptive nearest, footprint too-small
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
