---
nrhp_ref: '97001150'
name: Stroud School, Old
state: oklahoma
county: lincoln
city: Stroud
address: 1 mi. E of jct. of I-44 and OK 99
gers_id: 3167ce82-24ba-4a15-8b03-ef0eb726e406
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: assumptive nearest
  11.9m score28.1, identity_held'
lon: -96.68093645
lat: 35.75367219
eave_height_m: 3.9
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001150
sculpt: sculpt.py
anchor:
  lon: -96.68093645
  lat: 35.75367219
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000670e492d942b58c01af5b5d37be04140787302e4952b58c055b142db7be041409bedc0ef952b58c06577dc4b75e04140d83c5810942b58c094fb784375e04140853efd0c942b58c0ffbfa03b77e041404f2b3bb3932b58c0d540f33977e04140fc2ce0af932b58c08da262f778e04140e48b5132942b58c0b62110f978e04140670e492d942b58c01af5b5d37be04140
  bbox:
  - -96.6810264
  - 35.7535786
  - -96.6808891
  - 35.7537798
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
    noted, iteration continues; awaiting independent judge; identity_held: assumptive
    nearest 11.9m score28.1, identity_held'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001150 — Stroud School, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

WPA Old Stroud School rectangular one-story side-gable center dropped cross-gable porch polychromatic stone, paired+ribbon windows, two paneled doors transoms under porch four paired wood columns gable returns, brick chimney, west shed entry (photo).

## Match decision

Chosen GERS `3167ce82-24ba-4a15-8b03-ef0eb726e406` v4. assumptive nearest 11.9m score28.1, identity_held. Overture height 2.927117347717285.
Anchor = footprint ring vertex-mean (-96.68093645, 35.75367219), never the NRHP point
(-96.68115724899997, 35.75366543500007).
Frame u at 0.0deg, model rect u -8.13..4.28 v -10.35..11.9, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_v roof, eave 3.9 m / total 6.7 m.
2. Openings/features: 6 front bays, 2 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.86, 0.82, 0.72, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; ribbon/clerestory glazing band across front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest 11.9m score28.1, identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 97001150 Stroud School, Old
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 11.9m score28.1, identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: WPA Old Stroud School rectangular one-story side-gable center dropped cross-gable porch polychromatic stone, paired+ribbon windows, two paneled doors transoms under porch four paired wood columns gable returns, brick chimney, west shed entry (photo). Model: 1. Massing: footprint-rooted block, gable_v roof, eave 3.9 m / total 6.7 m. 2. Openings/features: 6 front bays, 2 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34 Match: Chosen GERS `3167ce82-24ba-4a15-8b03-ef0eb726e406` v4. assumptive nearest 11.9m score28.1, identity_held. Overture height 2.927117347717285. Anchor = footprint ring vertex-mean (-96.68093645, 35.75367219), never the NRHP point (-96.68115724899997, 35.75366543500007). Frame u at 0.0deg, model rect u  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 11.9m score28.1, identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; ribbon/clerestory glazing band across front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
