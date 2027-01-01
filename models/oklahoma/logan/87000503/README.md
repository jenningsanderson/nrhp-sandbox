---
nrhp_ref: '87000503'
name: Scottish Rite Temple
state: oklahoma
county: logan
city: Guthrie
address: 900 E. Oklahoma
gers_id: c066f92f-f170-40d8-9afe-7d7e2952b65d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.413678
lat: 35.878056
eave_height_m: 13.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000503
sculpt: sculpt.py
anchor:
  lon: -97.413678
  lat: 35.878056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000f981ab3c815a58c0605b3ffd67f0414035df77c2815a58c02aa4a1eb67f04140471c57c8815a58c0ea364d4464f0414023b9a1ce815a58c0a596f78260f041400ba88130815a58c0b1cee79260f04140f981ab3c815a58c0ead1af0859f04140b939950c805a58c0b548241b59f04140c51561d47f5a58c08b3f40ad58f04140550d67237c5a58c0202d29d258f041403de2a1397c5a58c0de6575615af0414010fae307785a58c02b31cf4a5af04140d6d3fd52755a58c049788c3c5af04140a0336953755a58c054347b455cf041406b93d453755a58c0e74306a85ff041407f130a11705a58c0343d72b55ff041403836960b705a58c012a1116c5cf04140a6a20cb06a5a58c06c7649415cf04140528da89a6a5a58c0e0cb8e9e6cf04140de495524705a58c0816731676cf04140c71e903a705a58c03befb5566af041406b93d453755a58c0cf0ab19f6af041406b93d453755a58c0c8b19a536ef0414002b3e7d77b5a58c0fd6838656ef04140550d67237c5a58c092280f666ef04140fcf213187c5a58c079b2f6d26ff041406b6e3b23805a58c079b2f6d26ff04140c4888e2e805a58c086329e526ff04140948b8c69815a58c01a2087776ff04140f981ab3c815a58c0605b3ffd67f04140
  bbox:
  - -97.414173
  - 35.877706
  - -97.412757
  - 35.878413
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000503 — Scottish Rite Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photo: Neo-Classical Revival Indiana limestone over steel/concrete, temple 260x270ft joined to earlier annex, complex 260x470ft two stories half-basement, west main facade large Doric engaged+free columns flat-roofed portico, central pediment, multi-light windows between columns, pitched skylight/atrium roof, auditorium pitched roof parapet, massive masonry unadorned rectangular openings. Photo facing east viewed.

## Match decision

Chosen GERS `c066f92f-f170-40d8-9afe-7d7e2952b65d` v1, score 134.3, dist 0.0 m,
area 7476 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 0.57 'Guthrie Scottish Rite Masonic Center'"].
score 134.3 point-in polygon-overlap 1.0 name Guthrie Scottish Rite Masonic Center; footprint is whole complex merged. Anchor = footprint ring vertex-mean (-97.413678, 35.878056), never the NRHP point
(-97.41366912444019, 35.87805453081983).

## Model / stages / palette / heights

1. Massing: footprint-rooted 82×72 m block at frame centre (-22, 0), u at -2°,
   front W, roof flat, eave 13.5 m / total 17.0 m.
2. Openings: 9 front bays, 11 side bays, floors [0, 5.5], window (1.6, 3.2) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.82, 0.78, 0.68, 1] roof [0.45, 0.46, 0.48, 1] accent [0.88, 0.82, 0.7, 1],
   texture ashlar.

Gaps/inference: complex/merged footprint; temple+annex massing simplified, colonnade regularised. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged: complex/merged footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 87000503 Scottish Rite Temple
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint merged: complex/merged footprint
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photo: Neo-Classical Revival Indiana limestone over steel/concrete, temple 260x270ft joined to earlier annex, complex 260x470ft two stories half-basement, west main facade large Doric engaged+free columns flat-roofed portico, central pediment, multi-light windows between columns, pitched skylight/atrium roof, auditorium pitched roof parapet, massive masonry unadorned rectangular openings. Photo facing east viewe Model: 1. Massing: footprint-rooted 82×72 m block at frame centre (-22, 0), u at -2°, front W, roof flat, eave 13.5 m / total 17.0 m. 2. Openings: 9 front bays, 11 side bays, floors [0, 5.5], window (1.6, 3.2) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in scul Match: score 134.3, dist 0.0 m, area 7476 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 0.57 'Guthrie Scottish Rite Masonic Center'"]. score 134.3 point-in polygon-overlap 1.0 name Guthrie Scottish Rite Masonic Center; footprint is wh Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged: complex/merged footprint
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
