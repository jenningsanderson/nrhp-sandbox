---
nrhp_ref: 11000218
name: Paonia First Christian Church
state: colorado
county: delta
city: Paonia
address: 235 Box Elder Ave.
gers_id: 6ada2e42-2f30-475b-85f0-86d38ba1df21
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.59271566
lat: 38.868274209999996
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000218
sculpt: sculpt.py
anchor:
  lon: -107.59271566
  lat: 38.868274209999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007ba75da7ece55ac081858208276f43406ef0cf56efe55ac02db53929276f4340f78ebf59efe55ac022c50089266f4340964c0460f2e55ac04b72c0ae266f434054a29174f2e55ac04232d3ac226f4340eb84e16defe55ac0ad44ea87226f43407a3fc978efe55ac0a25ae95a206f434045ed235cede55ac09c27e840206f43406950d955ede55ac03c8f4072216f434075b977c3ece55ac096928a6b216f43407ba75da7ece55ac081858208276f4340
  bbox:
  - -107.5929233
  - 38.8681718
  - -107.5925692
  - 38.8683826
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000218 — Paonia First Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read (58pp photos embedded; Photos placeholder))

Massive stone Romanesque Revival church, two stories full basement, sandstone foundation stuccoed. Multi-planed asphalt roof central hip with globe finial, projecting gables north/west/south, short east gabled wing. Round three-story crenellated northwest tower, graduated buttress, stained-glass double-hung windows, belt courses, arched third-story windows segmented stone arch surrounds. West facade main entrance porch/steps. Parsonage/garage separate, not modelled.

## Match decision

Point-in score 103.2; Overture name Sacred Heart Catholic Church is current use, same building. Complex 534 m² outline includes wings; church block modelled inside.
Chosen GERS `6ada2e42-2f30-475b-85f0-86d38ba1df21` v4, score 103.2, dist 0.0 m,
area 534 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.155547618865967.
Anchor = footprint ring vertex-mean (-107.59271566, 38.868274209999996), never the NRHP point [-107.59279250199995, 38.86832363000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.0×20.0 m block (u at 0.0°, front W), central hip + projecting gables + round NW tower.
2. Openings/features: arched stained-glass rows, west double door.
3. Refinement: crenellated tower top, globe finial, porch.

Heights eave 7.6 m / total 11.4 m — Eave 7.6m/total 11.4m hip, tower 13m; Overture 4.16m artefact.
Gaps/inference: East wing/parsonage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — delta/11000218

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Complex multi-gable/hip plan and east wing simplified inside 534 m2 outline; stained-glass openings generic.
footprintProblem: complex outline; church block modelled within
Pass bar: mean>=3.5, no category<3, footprint>=3.
