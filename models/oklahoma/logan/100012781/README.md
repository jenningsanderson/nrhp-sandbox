---
nrhp_ref: '100012781'
name: Melvin B. Tolson House
state: oklahoma
county: logan
city: Langston
address: 316 N. Tolson St.
gers_id: f1e0ee85-4c2c-46bc-8ed8-a15d84d86318
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: point-in-footprint score 90, margin 73 over
  next; awaiting independent judge'
lon: -97.255345
lat: 35.944887
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012781
sculpt: sculpt.py
anchor:
  lon: -97.255345
  lat: 35.944887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009dc13ae9585058c0cb45216ef3f841407f7a7df7585058c0baccfadef0f8414075d8333a565058c0d2e0b6b6f0f84140c8bf852b565058c0e359dd45f3f841409dc13ae9585058c0cb45216ef3f84140
  bbox:
  - -97.25543
  - 35.944846
  - -97.255259
  - 35.944929
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: point-in-footprint score 90, margin
    73 over next; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012781 — Melvin B. Tolson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NOT DIGITIZED: Text and Photos PDFs both placeholder (listed 2026-03-06, 316 N Tolson St). No architectural description retrieved; one-story frame house form inferred only from footprint 15.1x8.6m/130m2 and Overture height 3.8m, Langston bungalow context. Labelled inference, not photo/text reviewed.

## Match decision

Chosen GERS `f1e0ee85-4c2c-46bc-8ed8-a15d84d86318` v4, score 90.0, dist 0.0 m,
area 130 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score 90, margin 73 over next. Anchor = footprint ring vertex-mean (-97.255345, 35.944887), never the NRHP point
(-97.25541999999996, 35.944900000000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.8×8.5 m block at frame centre (0.0, -0.0), u at -2°,
   front W, roof gable_u, eave 3.4 m / total 5.6 m.
2. Openings: 4 front bays, 3 side bays, floors [0], window (0.9, 1.5) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.45, 0.46, 0.48, 1],
   texture clapboard.

Gaps/inference: identity_held evidence: form/materials/porch inferred; re-sculpt when nomination digitized. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("nomination not digitized; form/materials/openings inferred from footprint only, re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100012781 Melvin B. Tolson House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination not-digitized/substitute evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/2/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: nomination not digitized; form/materials/openings inferred from footprint only, re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED: Text and Photos PDFs both placeholder (listed 2026-03-06, 316 N Tolson St). No architectural description retrieved; one-story frame house form inferred only from footprint 15.1x8.6m/130m2 and Overture height 3.8m, Langston bungalow context. Labelled inference, not photo/text reviewed. Model: 1. Massing: footprint-rooted 14.8×8.5 m block at frame centre (0.0, -0.0), u at -2°, front W, roof gable_u, eave 3.4 m / total 5.6 m. 2. Openings: 4 front bays, 3 side bays, floors [0], window (0.9, 1.5) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in scu Match: score 90.0, dist 0.0 m, area 130 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score 90, margin 73 over next. Anchor = footprint ring vertex-mean (-97.255345, 35.944887), never the NRHP point (-97.25541999999996, 35.944900000000075). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 2.5/2.5/2/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: nomination not digitized; form/materials/openings inferred from footprint only, re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
