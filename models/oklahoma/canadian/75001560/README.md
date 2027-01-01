---
nrhp_ref: '75001560'
name: Red Cross Canteen
state: oklahoma
county: canadian
city: El Reno
address: Rock Island Depot
gers_id: f9fe664b-916d-4097-aedd-8011e76a1318
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.95856445
lat: 35.5308368
eave_height_m: 3.0
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001560
sculpt: sculpt.py
anchor:
  lon: -97.95856445
  lat: 35.5308368
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fc3905f9597d58c042d8dfc8f2c34140c0f34185597d58c0b4233031f1c34140dfb36444587d58c025abc722f2c341401afa27b8587d58c0b35f77baf3c34140fc3905f9597d58c042d8dfc8f2c34140
  bbox:
  - -97.9586165
  - 35.5307981
  - -97.9585124
  - 35.5308755
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001560 — Red Cross Canteen

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + 1918 Photo viewed. Red Cross Canteen: 14x24ft cedar hut, shallow hipped roof, gable sign CANTEEN EL RENO with red cross, small windows/door, beside Rock Island Depot; moved a few feet from original site. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `f9fe664b-916d-4097-aedd-8011e76a1318` v4, rescued Overture candidate (matches file had none/wrong point), area 45.2 m², sources ['Microsoft ML Buildings'].
matches: no candidates. Rescued nearest dist4.4m area45; depot footprint 702m2 at 10m rejected (separate ref 83002078); identity confident by size. Anchor = footprint ring vertex-mean (-97.95856445, 35.5308368), never the NRHP point [-97.95865849899997, 35.530859572000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.6×5.9 m block on footprint PCA axes (u at 24.2°), hip roof, 1 storey(s).
2. Openings: 3 front bays, 2 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: sign_band, cross_front, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 3.0 m / total 4.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("rescued candidate") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 75001560 Red Cross Canteen
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: rescued candidate
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + 1918 Photo viewed. Red Cross Canteen: 14x24ft cedar hut, shallow hipped roof, gable sign CANTEEN EL RENO with red cross, small windows/door, beside Rock Island Depot; moved a few feet from original site. Model: 1. Massing: footprint-rooted 7.6×5.9 m block on footprint PCA axes (u at 24.2°), hip roof, 1 storey(s). 2. Openings: 3 front bays, 2 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: sign_band, cross_front, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 45.2 m², sources ['Microsoft ML Buildings']. matches: no candidates. Rescued nearest dist4.4m area45; depot footprint 702m2 at 10m rejected (separate ref 83002078); identity confident by size. Anchor = footprint ring vertex-mean (- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: rescued candidate
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
