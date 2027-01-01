---
nrhp_ref: '81000461'
name: Tidal School
state: oklahoma
county: creek
city: Drumright
address: S of Drumright off OK 16
gers_id: e42455ee-75cc-4dea-86ae-ffde6bebbdf5
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: assumptive nearest 8.9m, score31.1;
  36.5x11.8m vs 118x35ft good'
lon: -96.5844805
lat: 35.96300678
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000461
sculpt: sculpt.py
anchor:
  lon: -96.5844805
  lat: 35.96300678
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ed9689c76a2558c0ee76bd3445fb4140e175a2c96a2558c026b094c041fb41409105f126642558c00236d6b441fb41409d26d824642558c0cbfcfe2845fb4140ed9689c76a2558c0ee76bd3445fb4140
  bbox:
  - -96.5846428
  - 35.9629427
  - -96.5842373
  - 35.9630495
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
    noted, iteration continues; awaiting judge; identity_held: assumptive nearest
    8.9m, score31.1; 36.5x11.8m vs 118x35ft good'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000461 — Tidal School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
c.1915 Tidal School, 35x118ft two-story red brick Georgian Revival, gabled composition roof, false-end chimneys E/W, projecting pedimented end bays front, twelve 9/9 second-floor + 6/6 first-floor front sash, arched west entrance double doors, wooden central belfry, south center double doors + eight 6/6.
Cache: `cache-ok6-1/81000461-Text.pdf`, `81000461-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `e42455ee-75cc-4dea-86ae-ffde6bebbdf5` v4, score 31.1, dist 8.9 m,
area 425.2 m², bbox 36.5×11.8 m, sources ['Microsoft ML Buildings'], evidence ['dist 8.9m'].
identity_held: assumptive nearest 8.9m, score31.1; 36.5x11.8m vs 118x35ft good. Anchor = footprint ring vertex-mean (-96.58448050, 35.96300678), never NRHP point [-96.58468210699999, 35.96287058200005].

## Model / stages / palette / heights
1. Massing: footprint-rooted 36.5×11.8 m block (ANG 0, front N), gable_u roof, eave 6.8 m / total 9.4 m.
2. Openings/features: 8-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.56, 0.32, 0.26, 1] ROOF [0.4, 0.37, 0.35, 1] ACCENT [0.85, 0.82, 0.75, 1] texture brick, from evidence.
Gaps: identity_held: assumptive nearest 8.9m, score31.1; 36.5x11.8m vs 118x35ft good. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest 8.9m, score31.1; 36.5x11.8m vs 118x35ft good") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 81000461 Tidal School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 8.9m, score31.1; 36.5x11.8m vs 118x35ft good
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: c.1915 Tidal School, 35x118ft two-story red brick Georgian Revival, gabled composition roof, false-end chimneys E/W, projecting pedimented end bays front, twelve 9/9 second-floor + 6/6 first-floor front sash, arched west entrance double doors, wooden central belfry, south center double doors + eight 6/6. Model: 1. Massing: footprint-rooted 36.5×11.8 m block (ANG 0, front N), gable_u roof, eave 6.8 m / total 9.4 m. 2. Openings/features: 8-bay × 2-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/band Match: score 31.1, dist 8.9 m, area 425.2 m², bbox 36.5×11.8 m, sources ['Microsoft ML Buildings'], evidence ['dist 8.9m']. identity_held: assumptive nearest 8.9m, score31.1; 36.5x11.8m vs 118x35ft good. Anchor = footprint ring vertex-mean (-96.58448050, 35.96300678), never NRHP point [-96.58468210699999,  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 8.9m, score31.1; 36.5x11.8m vs 118x35ft good
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
