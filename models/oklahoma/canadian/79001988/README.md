---
nrhp_ref: '79001988'
name: El Reno Hotel
state: oklahoma
county: canadian
city: El Reno
address: 300 S. Choctaw St.
gers_id: a03127b8-17d4-4352-bc3b-7a5405ecfcd1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held rescued candidate
lon: -97.95516222
lat: 35.53070903
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001988
sculpt: sculpt.py
anchor:
  lon: -97.95516222
  lat: 35.53070903
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002af004b1227d58c074ca4862eec34140068d4fb7227d58c06f13494fecc34140253ca1d71f7d58c0529e7939ecc34140cc214ecc1f7d58c09167f228f0c34140c55b4299217d58c0de605e36f0c341400d39b69e217d58c0a44ee559eec341402af004b1227d58c074ca4862eec34140
  bbox:
  - -97.9552439
  - 35.5306465
  - -97.9550658
  - 35.5307682
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held rescued candidate
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001988 — El Reno Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + gingerbread detail photo viewed. 1892 El Reno Hotel: modest 2-storey frame rectangular box SW corner Choctaw/Wade, gingerbread porches full length N+E fronts, separate outside doors N, hipped/low roof inferred, painted frame. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `a03127b8-17d4-4352-bc3b-7a5405ecfcd1` v4, rescued Overture candidate (matches file had none/wrong point), area 173.7 m², sources ['Microsoft ML Buildings'].
matches: no candidates. Rescued: nearest 118m2 rejected too small; chosen 174m2 16x13m W-SW dist39m by size/corner, identity_held. Anchor = footprint ring vertex-mean (-97.95516222, 35.53070903), never the NRHP point [-97.95495983099994, 35.53114317300003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.6×11.9 m block on footprint PCA axes (u at 19.8°), hip roof, 2 storey(s).
2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: porch_wrap, steps, chimney1; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 6.8 m / total 8.8 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held rescued candidate") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79001988 El Reno Hotel
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + gingerbread detail photo viewed. 1892 El Reno Hotel: modest 2-storey frame rectangular box SW corner Choctaw/Wade, gingerbread porches full length N+E fronts, separate outside doors N, hipped/low roof inferred, painted frame. Model: 1. Massing: footprint-rooted 14.6×11.9 m block on footprint PCA axes (u at 19.8°), hip roof, 2 storey(s). 2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: porch_wrap, steps, chimney1; wall/roof/accent palette from evidence; lettering not modelled. Match: rescued Overture candidate (matches file had none/wrong point), area 173.7 m², sources ['Microsoft ML Buildings']. matches: no candidates. Rescued: nearest 118m2 rejected too small; chosen 174m2 16x13m W-SW dist39m by size/corner, identity_held. Anchor = footprint ring vertex-mean (-97.95516222, 35. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 5 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held rescued candidate
footprintProblem: too-small
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
