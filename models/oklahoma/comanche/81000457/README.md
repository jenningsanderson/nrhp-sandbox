---
nrhp_ref: '81000457'
name: Buffalo Lodge
state: oklahoma
county: comanche
city: Cache
address: NW of Cache
gers_id: c1ac4063-8d50-4172-abb0-ffe375db8e18
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest-footprint match; awaiting
  judge'
lon: -98.71053685
lat: 34.73350921666667
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000457.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000457.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000457
sculpt: sculpt.py
anchor:
  lon: -98.71053685
  lat: 34.73350921666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005025b9b27aad58c031e076b2e55d4140323a20097bad58c0a5935b49e15d4140a5a2b1f677ad58c06f2475a7e05d41408d04bfb277ad58c073a72a23e45d4140e58b07a579ad58c0f6b3588ae45d4140e674fe9279ad58c0eabde776e55d41405025b9b27aad58c031e076b2e55d4140
  bbox:
  - -98.7106345
  - 34.7334184
  - -98.7104308
  - 34.7335723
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
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest-footprint match;
    awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000457 — Buffalo Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Buffalo Lodge 42x25ft8, structural cobblestone masonry, wood roof composition shingles, screened porches at south end of each unit, recessed main entrance double doors with 'Buffalo Lodge' concrete lintel (lettering not modelled), dormer over entrance for 1.5-story bedroom, tall concrete chimneys each apartment + tall brick kitchen flue stack. Section 7 read; Photos viewed.

## Match decision

nearest 224.7m2 at 17.4m score 22.6, margin 16.3; assumptive <=25m, size fits lodge+porches. identity_held.
Chosen GERS `c1ac4063-8d50-4172-abb0-ffe375db8e18` v4, score 22.6, dist 17.4 m,
area 224.7 m², sources ['Microsoft ML Buildings'], evidence ['dist 17.4m'].
Anchor = footprint ring vertex-mean (-98.71053685, 34.73350921666667), never the NRHP point [-98.71077318899995, 34.73332956200005].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 17.31×15.0 m on footprint axes (u at -7.1°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest-footprint match") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 3.8 m / total 6.4 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 81000457 Buffalo Lodge
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest-footprint match
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Buffalo Lodge 42x25ft8, structural cobblestone masonry, wood roof composition shingles, screened porches at south end of each unit, recessed main entrance double doors with 'Buffalo Lodge' concrete lintel (lettering not modelled), dormer over entrance for 1.5-story bedroom, tall concrete chimneys each apartment + tall brick kitchen flue stack. Section 7 read; Photos viewed. Model: 1. Massing: exact Overture footprint prism, 17.31×15.0 m on footprint axes (u at -7.1°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; lettering  Match: nearest 224.7m2 at 17.4m score 22.6, margin 16.3; assumptive <=25m, size fits lodge+porches. identity_held. score 22.6, dist 17.4 m, area 224.7 m², sources ['Microsoft ML Buildings'], evidence ['dist 17.4m']. Anchor = footprint ring vertex-mean (-98.71053685, 34.73350921666667), never the NRHP point Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest-footprint match
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
