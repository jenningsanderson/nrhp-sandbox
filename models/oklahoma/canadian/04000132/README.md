---
nrhp_ref: '04000132'
name: Jackson Conoco Service Station
state: oklahoma
county: canadian
city: El Reno
address: 301 S. Choctaw, (121 W. Wade)
gers_id: d7d0a93e-0bc8-41d1-b4a6-8cbe959f2473
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, canopy footprint rejected
lon: -97.95463145
lat: 35.5310532
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000132
sculpt: sculpt.py
anchor:
  lon: -97.95463145
  lat: 35.5310532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000018d8bedb177d58c0d964e833fbc341405edd0c92197d58c02630421dfbc34140bde54581197d58c0cf0a56e6f7c3414077e0f7ca177d58c0813ffcfcf7c3414018d8bedb177d58c0d964e833fbc34140
  bbox:
  - -97.9546857
  - 35.5310028
  - -97.9545772
  - 35.5311036
publishable: false
footprint_problem: merged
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
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, canopy footprint rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000132 — Jackson Conoco Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1934 Jackson Conoco: single-storey house-with-bays, T-plan bright white glazed brick, steep front-facing + side gables, chimney, large multi-pane windows, service bay wing with overhead door, canopy (later). Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `d7d0a93e-0bc8-41d1-b4a6-8cbe959f2473` v4, rescued Overture candidate (matches file had none/wrong point), area 102.8 m², sources ['Microsoft ML Buildings'].
matches: no candidates. Rescued: 551m2 canopy/merged footprint E rejected; chosen 103m2 10x11m cottage footprint dist26m S, identity_held. Anchor = footprint ring vertex-mean (-97.95463145, 35.5310532), never the NRHP point [-97.95459296399997, 35.53136540000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.9×9.5 m block on footprint PCA axes (u at -87.7°), gable_v roof, 1 storey(s).
2. Openings: 3 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: chimney1, garage_bays, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 3.8 m / total 7.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band and awning brackets; service/garage bay door with header on front. Addresses judge's largest discrepancy ("identity/footprint held: identity_held, canopy footprint rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04000132 Jackson Conoco Service Station
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held, canopy footprint rejected
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1934 Jackson Conoco: single-storey house-with-bays, T-plan bright white glazed brick, steep front-facing + side gables, chimney, large multi-pane windows, service bay wing with overhead door, canopy (later). Model: 1. Massing: footprint-rooted 10.9×9.5 m block on footprint PCA axes (u at -87.7°), gable_v roof, 1 storey(s). 2. Openings: 3 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: chimney1, garage_bays, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 102.8 m², sources ['Microsoft ML Buildings']. matches: no candidates. Rescued: 551m2 canopy/merged footprint E rejected; chosen 103m2 10x11m cottage footprint dist26m S, identity_held. Anchor = footprint ring vertex-mean (-97.95463 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 1 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held, canopy footprint rejected
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band and awning brackets; service/garage bay door with header on front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
