---
nrhp_ref: '83002111'
name: Okmulgee Public Library
state: oklahoma
county: okmulgee
city: Okmulgee
address: 218 S. Okmulgee Ave.
gers_id: 6b718176-7a47-4436-a5ac-2f84618d7fe4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.97564558
lat: 35.62177808
eave_height_m: 5.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002111
sculpt: sculpt.py
anchor:
  lon: -95.97564558
  lat: 35.62177808
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000059fd6c3f74fe57c0f89b9a159bcf4140dc966d4c74fe57c0bb2c81ef91cf4140ccef349971fe57c0bb2c81ef91cf41408429caa571fe57c01fecb9f193cf4140b53dd57c70fe57c025f1a8e793cf414091da1f8370fe57c0b52792f991cf41408d576a076dfe57c01b07a8ba91cf4140938a6b216dfe57c05d7bb0d69acf4140b53dd57c70fe57c05d7bb0d69acf41400e411f7670fe57c00b2769fe98cf4140efc517ed71fe57c0edb199e898cf414049c961e671fe57c06fe6a1009bcf414059fd6c3f74fe57c0f89b9a159bcf4140
  bbox:
  - -95.9758483
  - 35.6216348
  - -95.9754046
  - 35.6219203
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002111 — Okmulgee Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1921 Okmulgee Public Library: 1-storey buff brick/limestone Georgian Revival, flat roof 2ft parapet, ~80x105ft stepped rear, 6 round-arch facade windows +3 each side, projecting pedimented pavilion entry with paired Corinthian pilasters, modillioned cornice, limestone base/water table, inscription frieze. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `6b718176-7a47-4436-a5ac-2f84618d7fe4` v2, score 54.7, dist 10.3 m, area 1115.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 54.7 dist10.3 name-sim 1.00; area1115 vs documented ~780m2, footprint oversize/additions. Anchor = footprint ring vertex-mean (-95.97564558, 35.62177808), never the NRHP point [-95.97553944799995, 35.62154583900008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.8×36.2 m block on footprint PCA axes (u at -81.3°), flat roof, 1 storey(s).
2. Openings: 7 front bays, 5 side bays per floor, arch openings per evidence/photo rhythm.
3. Features/materials: portico_pavilion, band, steps, sign_band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 5.6 m / total 6.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet. Addresses judge's largest discrepancy ("footprint too-big: footprint oversize vs documented plan") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002111 Okmulgee Public Library
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: footprint oversize vs documented plan
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1921 Okmulgee Public Library: 1-storey buff brick/limestone Georgian Revival, flat roof 2ft parapet, ~80x105ft stepped rear, 6 round-arch facade windows +3 each side, projecting pedimented pavilion entry with paired Corinthian pilasters, modillioned cornice, limestone base/water table, inscription frieze. Model: 1. Massing: footprint-rooted 30.8×36.2 m block on footprint PCA axes (u at -81.3°), flat roof, 1 storey(s). 2. Openings: 7 front bays, 5 side bays per floor, arch openings per evidence/photo rhythm. 3. Features/materials: portico_pavilion, band, steps, sign_band; wall/roof/accent palette from evidence; lettering not mo Match: score 54.7, dist 10.3 m, area 1115.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 54.7 dist10.3 name-sim 1.00; area1115 vs documented ~780m2, footprint oversize/additions. Anchor = footprint ring vertex-mean (-95.97564558, 35.62177808), never the NRHP point [-95.97553944799995, 35. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 7 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: footprint oversize vs documented plan
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
