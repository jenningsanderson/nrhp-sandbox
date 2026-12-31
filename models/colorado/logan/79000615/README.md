---
nrhp_ref: 79000615
name: Logan County Courthouse
state: colorado
county: logan
city: Sterling
address: Main St.
gers_id: 7c30a686-47ba-413b-811b-1375fd1b1cc3
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20968599199999
lat: 40.623566136
eave_height_m: 9.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000615.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000615.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000615
sculpt: sculpt.py
anchor:
  lon: -103.20968599199999
  lat: 40.623566136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001900000022ecca1d6ccd59c0a5d8d138d44f4440b67af3c06ccd59c0ab9509bfd44f4440f2d7bf466dcd59c0a0916346d34f4440d4d51d8b6dcd59c0fff5c07dd34f4440f7d912036ecd59c0b25eb12bd24f444015c20f736ecd59c0adbb1ef1d04f44404b7c49be6dcd59c0c545a45cd04f444092b5e10b6ecd59c09cb28982cf4f44403f02dab16ccd59c019c00067ce4f4440c2c9ece26ccd59c02c4597dccd4f4440815028556ccd59c0f0fed368cd4f4440e7bc10bc6bcd59c0bbbdffeacc4f44402e55698b6bcd59c07fb9bb73cd4f4440593673486acd59c0c73da76acc4f4440357799066acd59c0afe13323cd4f4440ac09586169cd59c01465259ccc4f4440480268ef67cd59c0d7dea7aad04f4440a1eb0c9d68cd59c0ad174339d14f4440364fbf5568cd59c0a0f3bf01d24f44401217804669cd59c041d1e1c6d24f44404156010869cd59c058f90a77d34f44409a6a1ca06acd59c05292bfc5d44f4440bd12edcf6acd59c04cd5873fd44f4440a5129ed06bcd59c03aac1512d54f444022ecca1d6ccd59c0a5d8d138d44f4440
  bbox:
  - -103.2098663
  - 40.6234258
  - -103.2094687
  - 40.6236899
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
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

# 79000615 — Logan County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive nearest 11.2m, name/address convergence. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

2.5-story+basement courthouse beige-white brick terra-cotta quoins, metallic central dome, dormer each facade, chimney, triangular-pediment main entrance medallion, arched 1st/ flat-arch keystone 2nd windows, dentil cornice. Photo1 viewed.

## Match decision

Chosen GERS `7c30a686-47ba-413b-811b-1375fd1b1cc3` v3, candidate #0, score 28.8, dist 11.2 m,
area 626.8 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 11.2m'].
Footprint problem: assumptive nearest 11.2m, name/address convergence.
Anchor = footprint ring vertex-mean (-103.20968599199999, 40.623566136), never the NRHP point [-103.20933816599995, 40.62353799600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.4×26.5 m block on footprint axes (u at 148.9°,
   front at +v), hip roof, eave 9.6 m / total 13.5 m.
2. Openings/features: 5 front bays, 2 floor(s), arch windows, central door;
   features: dome,dormers,steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.85, 0.8, 0.7, 1] roof [0.45, 0.48, 0.5, 1],
   texture brick/terra-cotta. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 79000615 Logan County Courthouse

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3, materials/color 3.5, footprint fit 3 (mean 3.20)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: metallic central dome sunken/token and pedimented entrance medallion weak; arched/flat-arch window hierarchy simplified
footprintProblem: none
