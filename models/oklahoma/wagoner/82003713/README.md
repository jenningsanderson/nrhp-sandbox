---
nrhp_ref: '82003713'
name: Parkinson, Frederick, House
state: oklahoma
county: wagoner
city: Wagoner
address: 407 3rd St., NE
gers_id: b4f4c294-f3e5-4bfa-afb6-b3582a3468b8
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: identity_held: rejected 49m2 nearest fragment;
  chose 192m2 candidate dist31.6m matching 36x52ft size; awaiting independent judge'
lon: -95.373238
lat: 35.96304
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003713.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003713.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003713
sculpt: sculpt.py
anchor:
  lon: -95.373238
  lat: 35.96304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c1cea854e4d757c06b4ab20e47fb41402005f467e4d757c03d62f4dc42fb414015bfcef2e1d757c04f71c1be42fb4140ec2818dfe1d757c07c597ff046fb4140c1cea854e4d757c06b4ab20e47fb4140
  bbox:
  - -95.373316
  - 35.962974
  - -95.373161
  - 35.963106
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: identity_held: rejected 49m2 nearest
    fragment; chose 192m2 candidate dist31.6m matching 36x52ft size; awaiting independent
    judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003713 — Parkinson, Frederick, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Territorial Homes text+photos: 2.5-story T-shaped clapboard 36x52ft clipped gable intersecting gable, front two-story three-sided bay, two-story front porch square columns lattice balcony brick piers, side pergola/porte-cochere columns, gambrel-like side gable, enclosed upper side porch. Photos viewed.

## Match decision

Chosen GERS `b4f4c294-f3e5-4bfa-afb6-b3582a3468b8` v4, score 8.4, dist 31.6 m,
area 192 m², sources Microsoft ML Buildings, evidence [].
identity_held: rejected 49m2 nearest fragment; chose 192m2 candidate dist31.6m matching 36x52ft size. Anchor = footprint ring vertex-mean (-95.373238, 35.963040), never the NRHP point
(-95.37328787199999, 35.96339109300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.0×15.8 m block at frame centre (0.0, 0.0), u at 0°,
   front S, roof cross, eave 6.4 m / total 9.4 m.
2. Openings: 4 front bays, 4 side bays, floors [0, 3.2], window (0.95, 1.8) m
   kind rect, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.92, 0.9, 0.84, 1] roof [0.25, 0.24, 0.23, 1] accent [0.55, 0.32, 0.26, 1],
   texture clapboard.

Gaps/inference: identity confidence medium-low; distance >25m flagged. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; hayloft door in front gable and entry cover. Addresses judge's largest discrepancy ("identity/footprint held: 'identity_held: identity_held: rejected 49m2 nearest fragment; chose 192m2 candidate dist31.6m matching 36x52ft size; awaiting independent judge'") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003713 Parkinson, Frederick, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: rejected 49m2 nearest fragment; chose 192m2 candidate dist31.6m matching 36x52ft size; awaiting independent judge'
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Territorial Homes text+photos: 2.5-story T-shaped clapboard 36x52ft clipped gable intersecting gable, front two-story three-sided bay, two-story front porch square columns lattice balcony brick piers, side pergola/porte-cochere columns, gambrel-like side gable, enclosed upper side porch. Photos viewed. Model: 1. Massing: footprint-rooted 11.0×15.8 m block at frame centre (0.0, 0.0), u at 0°, front S, roof cross, eave 6.4 m / total 9.4 m. 2. Openings: 4 front bays, 4 side bays, floors [0, 3.2], window (0.95, 1.8) m kind rect, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in  Match: score 8.4, dist 31.6 m, area 192 m², sources Microsoft ML Buildings, evidence []. identity_held: rejected 49m2 nearest fragment; chose 192m2 candidate dist31.6m matching 36x52ft size. Anchor = footprint ring vertex-mean (-95.373238, 35.963040), never the NRHP point (-95.37328787199999, 35.9633910930 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: 'identity_held: identity_held: rejected 49m2 nearest fragment; chose 192m2 candidate dist31.6m matching 36x52ft size; awaiting independent judge'
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; hayloft door in front gable and entry cover. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
