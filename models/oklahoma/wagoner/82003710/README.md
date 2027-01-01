---
nrhp_ref: '82003710'
name: Gibson, John W., House
state: oklahoma
county: wagoner
city: Wagoner
address: 402 S. McQuarrie
gers_id: 63602163-75e6-4e89-8458-901df3b22deb
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held assumptive nearest 8.5m score31.5
  area126m2 (porch/bay shape); awaiting independent judge'
lon: -95.367275
lat: 35.956441
eave_height_m: 6.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003710
sculpt: sculpt.py
anchor:
  lon: -95.367275
  lat: 35.956441
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bd7acb8b82d757c023090ca36afa414071b8454f80d757c0e71e6d776afa414047228f3b80d757c02d4f31186dfa414047d73b9281d757c0338232326dfa41400b1baf8a81d757c0c27e99396efa41405828887082d757c0f735374b6efa4140bd7acb8b82d757c023090ca36afa4140
  bbox:
  - -95.367343
  - 35.956374
  - -95.367202
  - 35.956491
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held assumptive nearest 8.5m
    score31.5 area126m2 (porch/bay shape); awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003710 — Gibson, John W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Territorial Homes text+photos: 2.5-story New England clapboard/wood-shingle 40x50ft Dutch gambrel roof, south three-sided two-story bay, front projecting gable dormer elliptical tracery + wall dormer lattice tracery, front 1/1 fanlight window, 5ft porch 25ft front wraps north, tapered posts lattice foundation, fish-scale shingle bands, one interior chimney north. Photos viewed.

## Match decision

Chosen GERS `63602163-75e6-4e89-8458-901df3b22deb` v4, score 31.5, dist 8.5 m,
area 126 m², sources Microsoft ML Buildings, evidence ['dist 8.5m'].
identity_held assumptive nearest 8.5m score31.5 area126m2 (porch/bay shape). Anchor = footprint ring vertex-mean (-95.367275, 35.956441), never the NRHP point
(-95.36725516999996, 35.95629919400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×15.2 m block at frame centre (0.28, -0.92), u at 0°,
   front W, roof gable_v, eave 6.2 m / total 10.2 m.
2. Openings: 3 front bays, 4 side bays, floors [0, 3.1], window (0.95, 1.8) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.88, 0.82, 0.7, 1],
   texture clapboard.

Gaps/inference: gambrel approximated steep gable+dormers; footprint smaller than 40x50ft. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held assumptive nearest 8.5m score31.5 area126m2 (porch/bay shape); awaiting independent judge'") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003710 Gibson, John W., House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held assumptive nearest 8.5m score31.5 area126m2 (porch/bay shape); awaiting independent judge'
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Territorial Homes text+photos: 2.5-story New England clapboard/wood-shingle 40x50ft Dutch gambrel roof, south three-sided two-story bay, front projecting gable dormer elliptical tracery + wall dormer lattice tracery, front 1/1 fanlight window, 5ft porch 25ft front wraps north, tapered posts lattice foundation, fish-scale shingle bands, one interior chimney north. Photos viewed. Model: 1. Massing: footprint-rooted 12.2×15.2 m block at frame centre (0.28, -0.92), u at 0°, front W, roof gable_v, eave 6.2 m / total 10.2 m. 2. Openings: 3 front bays, 4 side bays, floors [0, 3.1], window (0.95, 1.8) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage  Match: score 31.5, dist 8.5 m, area 126 m², sources Microsoft ML Buildings, evidence ['dist 8.5m']. identity_held assumptive nearest 8.5m score31.5 area126m2 (porch/bay shape). Anchor = footprint ring vertex-mean (-95.367275, 35.956441), never the NRHP point (-95.36725516999996, 35.95629919400005). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held assumptive nearest 8.5m score31.5 area126m2 (porch/bay shape); awaiting independent judge'
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; hayloft door in front gable and entry cover. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
