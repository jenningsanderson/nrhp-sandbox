---
nrhp_ref: 00000178
name: El Reno Municipal Swimming Pool Bath House
state: oklahoma
county: canadian
city: El Reno
address: 715 S. Morrison
gers_id: 2c33466b-ebcf-45ce-b215-4bc2436baa32
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held rescued candidate, footprint
  partial
lon: -97.96523357
lat: 35.52554862
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000178
sculpt: sculpt.py
anchor:
  lon: -97.96523357
  lat: 35.52554862
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a1f07e81c57d58c0c36169e047c341408edb792cc77d58c0b7578bf447c341406a8fcd44c77d58c0a213f87942c34140b3446799c57d58c043ddac6642c34140a1f07e81c57d58c0c36169e047c34140
  bbox:
  - -97.9652874
  - 35.5254639
  - -97.9651798
  - 35.5256334
publishable: false
footprint_problem: none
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
    iteration continues; awaiting judge; identity_held rescued candidate, footprint
    partial
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000178 — El Reno Municipal Swimming Pool Bath House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 materials + Photos viewed. 1935 Mission/Spanish Colonial Revival bath house: concrete/clay-tile + brick trim, stepped/curved parapet gables, small steel windows, central entry, 1-storey wings flanking taller centre, flat/asphalt roof behind parapet. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `2c33466b-ebcf-45ce-b215-4bc2436baa32` v4, rescued Overture candidate (matches file had none/wrong point), area 170.6 m², sources ['Microsoft ML Buildings'].
matches file: no candidates (Overture fetch hole). Rescued part-40: nearest dist16.8m area171 10x19m W of point; assumptive, identity_held, footprint partial. Anchor = footprint ring vertex-mean (-97.96523357, 35.52554862), never the NRHP point [-97.96501307899996, 35.52559469300007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0×12.0 m block on footprint PCA axes (u at 88.4°), flat roof, 1 storey(s).
2. Openings: 7 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: parapet_step, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 4.6 m / total 5.6 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: identity_held rescued candidate, footprint partial") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 00000178 El Reno Municipal Swimming Pool Bath House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate, footprint partial
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 materials + Photos viewed. 1935 Mission/Spanish Colonial Revival bath house: concrete/clay-tile + brick trim, stepped/curved parapet gables, small steel windows, central entry, 1-storey wings flanking taller centre, flat/asphalt roof behind parapet. Model: 1. Massing: footprint-rooted 24.0×12.0 m block on footprint PCA axes (u at 88.4°), flat roof, 1 storey(s). 2. Openings: 7 front bays, 3 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: parapet_step, steps; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 170.6 m², sources ['Microsoft ML Buildings']. matches file: no candidates (Overture fetch hole). Rescued part-40: nearest dist16.8m area171 10x19m W of point; assumptive, identity_held, footprint partial. Anchor = footprint ring ve Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate, footprint partial
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds cornice/parapet cap band and raised front parapet. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
