---
nrhp_ref: '84003099'
name: LeFlore County Courthouse
state: oklahoma
county: le_flore
city: Poteau
address: Courthouse Sq.
gers_id: 5422627b-15a8-4826-8d54-5cf1e2e70ffb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held merged footprint
lon: -94.62418215
lat: 35.05452767
eave_height_m: 10.5
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003099
sculpt: sculpt.py
anchor:
  lon: -94.62418215
  lat: 35.05452767
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000200000007f8fb05efba757c0e8ce5d5cf48641404477ff0efba757c0186d9f9ff3864140c6f3be96fca757c0858b2661f08641401c8ef85ff8a757c031c6d166e6864140edc7dc6bf7a757c0e883656ce8864140644392b4f6a757c072f7de84e7864140b47cb83ff2a757c097804ef7f0864140f964c570f5a757c0dc7cc800f5864140831d5abff4a757c0e7806e79f686414006137f14f5a757c0701cc242f786414024fe17bef4a757c075abe7a4f78641406064b8f0f2a757c0658ee55df586414091a97125f1a757c0cea8f92af98641401aefd819f0a757c0ec5113d8f78641401460b3b7efa757c01cea1ca8f8864140748291f2eea757c0dbe621aef78641400f7ba180eda757c0749f77befa8641401a208777efa757c0baa1293bfd864140f821ca72eda757c005ffb682018741407b794b83eca757c024d6e253008741402fba6180e9a757c01ae725b506874140e2783e03eaa757c038143e5b07874140f4fdd478e9a757c01f42018008874140215c5c3eeda757c00b218c440d8741405d8b16a0eda757c0714859750c874140e50f6157eea757c0e7d4df5c0d874140b4684b67f1a757c0c111eedf06874140ae940acff0a757c009f2fd1e06874140174dc2e0f5a757c0d38d0b62fb86414029e6c52ef6a757c06ddc07c5fb8641408cb6cfcff9a757c05e6919a9f78641407f8fb05efba757c0e8ce5d5cf4864140
  bbox:
  - -94.6247918
  - 35.0539063
  - -94.623625
  - 35.0550953
publishable: false
footprint_problem: merged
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
    iteration continues; awaiting independent judge; identity_held merged footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003099 — LeFlore County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1926 three-story rectangular yellow brick courthouse, brick pilasters separating large window bays on front, crossbar-ornamented top lights, projecting cornice + low brick parapet with 'LeFlore County Court House' lettering, wide four shallow steps to front entrance. Photo: 7 large bays.

## Match decision

Chosen GERS `5422627b-15a8-4826-8d54-5cf1e2e70ffb` v4, score 90.0, dist 0.0 m,
area 4697.5 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint but footprint 4697.5m2 / 141.7x47.6m extents is merged courthouse-square complex; modelled historic block only (36x18m from photo bays), footprintProblem merged, identity_held for placement within complex.
Anchor = footprint ring vertex-mean (-94.62418215, 35.05452767), never the NRHP point
(-94.62449417799996, 35.054144430000065). Identity: identity_held merged footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.0×18.0 m block on footprint axes
   (u at -127.9°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (7 front / 4 side bays,
   3 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.72, 0.58, 0.4, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture brick.
Heights eave 10.5 m / total 11.3 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: merged footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003099 LeFlore County Courthouse
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1926 three-story rectangular yellow brick courthouse, brick pilasters separating large window bays on front, crossbar-ornamented top lights, projecting cornice + low brick parapet with 'LeFlore County Court House' lettering, wide four shallow steps to front entrance. Photo: 7 large bays. Model: 1. Massing: footprint-rooted 36.0×18.0 m block on footprint axes (u at -127.9°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (7 front / 4 side bays, 3 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in scul Match: score 90.0, dist 0.0 m, area 4697.5 m², sources ['Microsoft ML Buildings']. score 90 point-in-footprint but footprint 4697.5m2 / 141.7x47.6m extents is merged courthouse-square complex; modelled historic block only (36x18m from photo bays), footprintProblem merged, identity_held for placement within Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
