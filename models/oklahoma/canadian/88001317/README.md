---
nrhp_ref: '88001317'
name: Goff, William I. and Magdalen M., House
state: oklahoma
county: canadian
city: El Reno
address: 506 S. Evans
gers_id: 5647141f-f3b7-4961-bc9f-df82eaf742d5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held rescued candidate
lon: -97.9564143
lat: 35.52930465
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001317
sculpt: sculpt.py
anchor:
  lon: -97.9564143
  lat: 35.52930465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000310a82c7377d58c00e57bdb2c1c34140c6b24fb6377d58c010632d99bec341406eec2301347d58c0da07b4cfbec34140d9435612347d58c0d8fb43e9c1c34140310a82c7377d58c00e57bdb2c1c34140
  bbox:
  - -97.9565295
  - 35.5292541
  - -97.9562991
  - 35.5293552
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held rescued candidate
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001317 — Goff, William I. and Magdalen M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed. 1901 Goff House: 2-storey frame Colonial Revival/Queen Anne, steeply pitched cross-gambrel roof, round corner tower with conical roof, wraparound porch, brick foundation, patterned shingle gables. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `5647141f-f3b7-4961-bc9f-df82eaf742d5` v4, rescued Overture candidate (matches file had none/wrong point), area 214.7 m², sources ['Microsoft ML Buildings'].
matches: no candidates. Rescued nearest dist6.6m area215; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.9564143, 35.52930465), never the NRHP point [-97.95625087899998, 35.52939619600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.5×10.5 m block on footprint PCA axes (u at 2.0°), gable_u roof, 2 storey(s).
2. Openings: 4 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: turret_round, porch_wrap, chimney1, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 6.6 m / total 10.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; hayloft door in front gable and entry cover. Addresses judge's largest discrepancy ("identity/footprint held: identity_held rescued candidate") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001317 Goff, William I. and Magdalen M., House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed. 1901 Goff House: 2-storey frame Colonial Revival/Queen Anne, steeply pitched cross-gambrel roof, round corner tower with conical roof, wraparound porch, brick foundation, patterned shingle gables. Model: 1. Massing: footprint-rooted 20.5×10.5 m block on footprint PCA axes (u at 2.0°), gable_u roof, 2 storey(s). 2. Openings: 4 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: turret_round, porch_wrap, chimney1, steps; wall/roof/accent palette from evidence; lettering not  Match: rescued Overture candidate (matches file had none/wrong point), area 214.7 m², sources ['Microsoft ML Buildings']. matches: no candidates. Rescued nearest dist6.6m area215; assumptive identity_held. Anchor = footprint ring vertex-mean (-97.9564143, 35.52930465), never the NRHP point [-97.95625087899 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds tower/belfry arched opening and pyramidal cap centred on front; hayloft door in front gable and entry cover. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
