---
nrhp_ref: '84003116'
name: Conklin House
state: oklahoma
county: lincoln
city: Chandler
address: 206 W. 8th St.
gers_id: 4849bd62-809b-42c1-9603-e7d5fb748683
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: assumptive nearest
  footprint 13.1m score26.9, identity_held'
lon: -96.88252485
lat: 35.70285305
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003116
sculpt: sculpt.py
anchor:
  lon: -96.88252485
  lat: 35.70285305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000ed1329c7c3858c021318b9af9d94140f6775b8e7c3858c0e8fc6f80f4d941401583d1f6793858c0b273e492f4d941402ddca8047a3858c0eba7ffacf9d941400ed1329c7c3858c021318b9af9d94140
  bbox:
  - -96.8826056
  - 35.7027741
  - -96.8824441
  - 35.702932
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
    noted, iteration continues; awaiting independent judge; identity_held: assumptive
    nearest footprint 13.1m score26.9, identity_held'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003116 — Conklin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story three-bay white clapboard Conklin House, hipped roof two intersecting cross gables dormers fishscale shingles, veranda S+E twelve Tuscan columns, two-tier south portico balcony paired columns, west two-story bay on brick columns (photo).

## Match decision

Chosen GERS `4849bd62-809b-42c1-9603-e7d5fb748683` v4. assumptive nearest footprint 13.1m score26.9, identity_held. Overture height 5.662873268127441.
Anchor = footprint ring vertex-mean (-96.88252485, 35.70285305), never the NRHP point
(-96.88244648099999, 35.70265738100005).
Frame u at 0.0deg, model rect u -7.3..7.3 v -8.73..8.73, front S.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 7.0 m / total 10.2 m.
2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.9, 0.87, 0.8, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.32, 0.38, 0.42, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest footprint 13.1m score26.9, identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003116 Conklin House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest footprint 13.1m score26.9, identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 2.5-story three-bay white clapboard Conklin House, hipped roof two intersecting cross gables dormers fishscale shingles, veranda S+E twelve Tuscan columns, two-tier south portico balcony paired columns, west two-story bay on brick columns (photo). Model: 1. Massing: footprint-rooted block, hip roof, eave 7.0 m / total 10.2 m. 2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.9, 0.87, 0.8, 1] ROOF [0.38, 0.36, 0.34, 1] Match: Chosen GERS `4849bd62-809b-42c1-9603-e7d5fb748683` v4. assumptive nearest footprint 13.1m score26.9, identity_held. Overture height 5.662873268127441. Anchor = footprint ring vertex-mean (-96.88252485, 35.70285305), never the NRHP point (-96.88244648099999, 35.70265738100005). Frame u at 0.0deg, mod Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (20 effective win calls, 10 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest footprint 13.1m score26.9, identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
