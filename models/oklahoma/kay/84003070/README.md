---
nrhp_ref: '84003070'
name: Kay County Courthouse
state: oklahoma
county: kay
city: Newkirk
address: Courthouse Sq.
gers_id: b07d70d5-a601-47d5-a1bc-9f2975d15f02
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.0542569
lat: 36.88109143
eave_height_m: 12.5
total_height_m: 16.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003070
sculpt: sculpt.py
anchor:
  lon: -97.0542569
  lat: 36.88109143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000da594f08784358c038691a14cd704240d8d479547c4358c0c1f00005cd704240615c60457c4358c0f69e2523c2704240abd5b210784358c06d173f32c27042402853bb15784358c00c5fbaa4c57042406a2edc5e774358c0cb9d3ea7c57042407b6bbb64774358c03aeb538ec97042405ddc4603784358c07baccf8bc9704240da594f08784358c038691a14cd704240
  bbox:
  - -97.0544635
  - 36.8809246
  - -97.0541608
  - 36.8812585
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003070 — Kay County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, sparse Section 7 read, photo viewed. Kay County Courthouse large rectangular raised basement attic story hipped tiled roof central monumental portico Ionic columns raised entrance broad stairs monumental pediment ornamented tympanum frieze inscription (lettering not modelled) four urns parapet attic set back; Neo-Classical/Second Renaissance Revival.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `b07d70d5-a601-47d5-a1bc-9f2975d15f02` v2, score 130.0, dist 0.0 m,
area 896.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 130 point-in exact name area 896 height 16.6; confident.
Anchor = footprint ring vertex-mean (-97.05425690, 36.88109143), never the NRHP point [-97.05421111099997, 36.88097195200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-18.43,18.28] v[-18.24,8.5] m on footprint axes
   (u at -89.5°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 12.5 m / total 16.6 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003070 Kay County Courthouse
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, sparse Section 7 read, photo viewed. Kay County Courthouse large rectangular raised basement attic story hipped tiled roof central monumental portico Ionic columns raised entrance broad stairs monumental pediment ornamented tympanum frieze inscription (lettering not modelled) four urns parapet attic set back; Neo-Classical/Second Renaissance Revival. Model: 1. Massing: footprint-rooted rect u[-18.43,18.28] v[-18.24,8.5] m on footprint axes (u at -89.5°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 130.0, dist 0.0 m, area 896.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 130 point-in exact name area 896 height 16.6; confident. Anchor = footprint ring vertex-mean (-97.05425690, 36.88109143), never the NRHP point [-97.05421111099997, 36.88097195200004]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, sparse Section 7 read, photo viewed. Kay County Courthouse large rectangular raised basement attic story hipped tiled roof central monumental portico Ionic columns raised entrance broad stairs monumental pediment ornamented tympanum frieze inscription (lettering not modelled) four urns Stage-5 fix components: porch_gable, parapet, arches, sign (evidence-supported: porch_gable, parapet, arches, sign; unsupported/generic: none); triangles 1160->1246, bbox [24.5, 16.6, 37.0]->[24.7, 16.6, 37.0] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
