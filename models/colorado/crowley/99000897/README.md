---
nrhp_ref: 99000897
name: Crowley School
state: colorado
county: crowley
city: Crowley
address: 301 Main St.
gers_id: 5b70223d-e51c-4f4a-82a4-c472f8aa18c6
overture_version: 1
status: finished
held_reason: null
lon: -103.85336582
lat: 38.194737020000005
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000897
sculpt: sculpt.py
anchor:
  lon: -103.85336582
  lat: 38.194737020000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008681f80a9cf659c0df94a8cdee1843406d020ccb9ff659c0329303d1ee1843409681b9cc9ff659c04167d2a6ea184340b000a60c9cf659c0ed6877a3ea1843408681f80a9cf659c0df94a8cdee184340
  bbox:
  - -103.8535034
  - 38.1946606
  - -103.8532741
  - 38.1947881
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000897 — Crowley School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1-story+raised basement red brick school 42x64ft, truncated hip asphalt roof, dentilled boxed cornice, trios round-arch windows, ornate wood-shingled cupola over front entry, central projecting entrance bay, concrete stairs curved brick sidewalls, white wood trim. Photo1 viewed.

## Match decision

Chosen GERS `5b70223d-e51c-4f4a-82a4-c472f8aa18c6` v1, candidate #0, score 90.0, dist 0.0 m,
area 282.7 m², name The Heritage Center, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-103.85336582, 38.194737020000005), never the NRHP point [-103.85340316399999, 38.19476436600007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.0×14.1 m block on footprint axes (u at 179.9°,
   front at +v), hip roof, eave 5.2 m / total 7.6 m.
2. Openings/features: 5 front bays, 1 floor(s), arch windows, central door;
   features: cupola,steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.55, 0.25, 0.2, 1] roof [0.35, 0.3, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 99000897 Crowley School

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 3, materials/color 4, footprint fit 4.5 (mean 3.60)
Verdict: PASS (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: ornate cupola is undersized/sunken into hip roof and projecting entrance bay with curved-wall stairs barely reads; trios of round-arch windows simplified to single arches
footprintProblem: none
