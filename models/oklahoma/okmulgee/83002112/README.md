---
nrhp_ref: '83002112'
name: St. Anthony's Catholic Church
state: oklahoma
county: okmulgee
city: Okmulgee
address: 515 S. Morton St.
gers_id: 0ff69c18-b87e-4919-9a8e-566b65c9ec22
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.97214038
lat: 35.61875878
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002112
sculpt: sculpt.py
anchor:
  lon: -95.97214038
  lat: 35.61875878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000d3ab5c0336fe57c0fabfd99c39cf4140605ad42739fe57c0cb0d2b8139cf414036c41d1439fe57c00f15996f33cf41408768194e3efe57c0aaab4c4233cf4140ec8c4a453efe57c04606b98b30cf41405dd2623a3efe57c08a7780272dcf41405cc3b1d334fe57c0ef0edf782dcf41407a2178d734fe57c0dc4191932ecf41409eb5db2e34fe57c0ee7e70992ecf4140ebae473c34fe57c0fef15eb532cf414038bc202235fe57c0c235d2ad32cf414091d6732d35fe57c0b57ba82336cf4140e45b696336fe57c0bb80971936cf41409d7ef55d36fe57c0dfd27b7434cf4140f6679a0b37fe57c0cd959c6e34cf41405ba3d41437fe57c0c628194a37cf414097efcffb35fe57c02b64535337cf4140d3ab5c0336fe57c0fabfd99c39cf4140
  bbox:
  - -95.9725528
  - 35.6185655
  - -95.971935
  - 35.6189457
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002112 — St. Anthony's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1927 St Anthony's: light stucco Spanish Revival, red-tile gable roof, curvilinear gables all sides, 2-storey arched portal facade with stained clerestories + cartouche, bell tower saucer dome, arcaded cloisters N+S, 2-storey NE wing 63x87ft, round-arch windows. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `0ff69c18-b87e-4919-9a8e-566b65c9ec22` v4, score 33.9, dist 6.1 m, area 1464.1 m², sources ['Microsoft ML Buildings'].
nearest dist6.1m score33.9 area1464 complex footprint; assumptive, identity confident by size/form, merged complex flag. Anchor = footprint ring vertex-mean (-95.97214038, 35.61875878), never the NRHP point [-95.97261731899994, 35.61864383000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.7×33.5 m block on footprint PCA axes (u at 10.3°), gable_v roof, 1 storey(s).
2. Openings: 3 front bays, 7 side bays per floor, arch openings per evidence/photo rhythm.
3. Features/materials: tower_bell, cloister, cross_front, steps, parapet_step; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 7.0 m / total 10.5 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; tower/belfry arched opening and pyramidal cap centred on front; balcony/veranda/screen railing rhythm with head band; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: complex footprint (church+wing+cloisters)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002112 St. Anthony's Catholic Church
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: complex footprint (church+wing+cloisters)
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1927 St Anthony's: light stucco Spanish Revival, red-tile gable roof, curvilinear gables all sides, 2-storey arched portal facade with stained clerestories + cartouche, bell tower saucer dome, arcaded cloisters N+S, 2-storey NE wing 63x87ft, round-arch windows. Model: 1. Massing: footprint-rooted 43.7×33.5 m block on footprint PCA axes (u at 10.3°), gable_v roof, 1 storey(s). 2. Openings: 3 front bays, 7 side bays per floor, arch openings per evidence/photo rhythm. 3. Features/materials: tower_bell, cloister, cross_front, steps, parapet_step; wall/roof/accent palette from evidence;  Match: score 33.9, dist 6.1 m, area 1464.1 m², sources ['Microsoft ML Buildings']. nearest dist6.1m score33.9 area1464 complex footprint; assumptive, identity confident by size/form, merged complex flag. Anchor = footprint ring vertex-mean (-95.97214038, 35.61875878), never the NRHP point [-95.972617318999 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 win calls, 9 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: complex footprint (church+wing+cloisters)
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; tower/belfry arched opening and pyramidal cap centred on front; balcony/veranda/screen railing rhythm with head band; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
