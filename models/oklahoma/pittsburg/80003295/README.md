---
nrhp_ref: '80003295'
name: Canadian Jail and Livery Stable
state: oklahoma
county: pittsburg
city: Canadian
address: Off OK 113
gers_id: cca688a9-2cf1-4f0b-87e8-9553fbdf4253
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 37.7 dist 2.3m area 87.5, 18.7x4.7m long
  narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated;
  identity_held, complex (two resources). Awaiting independent judge.'
lon: -95.65644528
lat: 35.17859457
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003295
sculpt: sculpt.py
anchor:
  lon: -95.65644528
  lat: 35.17859457
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac12769b01ea57c0becd2c53dd96414052b06b2002ea57c08281316cde964140fe1b6aca04ea57c0aeb02a0cdb96414022dedf4504ea57c07fbcfcf3d9964140ac12769b01ea57c0becd2c53dd964140
  bbox:
  - -95.6565424
  - 35.1785264
  - -95.6563481
  - 35.1786628
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 37.7 dist 2.3m area 87.5, 18.7x4.7m
    long narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated;
    identity_held, complex (two resources). Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003295 — Canadian Jail and Livery Stable

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Canadian Jail and Livery Stable: two structures 200ft apart - tiny 4.5x7ft brick/concrete jail (photo: brick, concrete flat roof, iron door, small barred window) and 35x20ft frame livery stable c.1900 with sheet-metal roof. Matched footprint is long/narrow, modelled as livery stable; jail not in this footprint and not modelled here.

## Match decision

Chosen GERS `cca688a9-2cf1-4f0b-87e8-9553fbdf4253` v4, score 37.7, dist 2.3 m,
area 87.5 m², sources ['Microsoft ML Buildings']. score 37.7 dist 2.3m area 87.5, 18.7x4.7m long narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated; identity_held, complex (two resources).
Anchor = footprint ring vertex-mean (-95.65644528, 35.17859457), never the NRHP point [-95.65635759399999, 35.178673408000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-9.35,9.35] v[-2.34,2.35] m on footprint axes
   (u at 37.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: score 37.7 dist 2.3m area 87.5, 18.7x4.7m long narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated; identity_held, complex (") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.6 m / total 5.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 80003295 Canadian Jail and Livery Stable
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 37.7 dist 2.3m area 87.5, 18.7x4.7m long narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated; identity_held, complex (two resources). Awaiting independent judge.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Canadian Jail and Livery Stable: two structures 200ft apart - tiny 4.5x7ft brick/concrete jail (photo: brick, concrete flat roof, iron door, small barred window) and 35x20ft frame livery stable c.1900 with sheet-metal roof. Matched footprint is long/narrow, modelled as livery stable; jail not in this footprint and not modelled here. Model: 1. Massing: footprint-rooted rect u[-9.35,9.35] v[-2.34,2.35] m on footprint axes (u at 37.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 37.7, dist 2.3 m, area 87.5 m², sources ['Microsoft ML Buildings']. score 37.7 dist 2.3m area 87.5, 18.7x4.7m long narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated; identity_held, complex (two resources). Anchor = footprint ring vertex-mean (-95.65644528, 35.1 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 1 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 37.7 dist 2.3m area 87.5, 18.7x4.7m long narrow footprint - closer to livery (65m2) than jail (3m2) but elongated/truncated; identity_held, complex (two resources). Awaiting independent judge.
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
