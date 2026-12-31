---
nrhp_ref: '83002133'
name: Hooker Woodframe Grain Elevator
state: oklahoma
county: texas
city: Hooker
address: Off Texas Ave.
gers_id: c115013a-e847-41df-b806-91edc28d3cda
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.2117259
lat: 36.86760785
eave_height_m: 13.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002133
sculpt: sculpt.py
anchor:
  lon: -101.2117259
  lat: 36.86760785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000077c311ff8b4d59c0abf875960f6f4240a098abd58d4d59c0d47723980f6f4240345882d68d4d59c01288d7f50b6f42400c83e8ff8b4d59c0e8082af40b6f424077c311ff8b4d59c0abf875960f6f4240
  bbox:
  - -101.2117821
  - 36.8675523
  - -101.2116697
  - 36.8676634
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002133 — Hooker Woodframe Grain Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held assumptive. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1926 Hooker wood-plank elevator, corrugated metal, stepped gable roof, single windows east/south/west loft; north loft loading bay, ground double door filled to single, metal loading spout; south lean-to unloading shed double doors east/west, SE metal shed swinging double doors. Photos viewed.

## Match decision

Chosen GERS `c115013a-e847-41df-b806-91edc28d3cda` v2, score 14.4, dist 25.6 m,
area 122.5 m², sources OpenStreetMap. score14.4 dist25.6 area122.5, 10.0x12.2m core+sheds, assumptive identity_held.
Anchor = footprint ring vertex-mean (-101.21172590, 36.86760785), never the NRHP point
(-101.21138237299999, 36.86767877500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.0×12.2 m block on footprint axes
   (u at 0°, centre offset 0,0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 13.0 m / total 19.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: deepened corrugated metal, stepped spout, enlarged loading bay and shed doors, ribs. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 83002133 Hooker Woodframe Grain Elevator
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 14.4, 25.6m); loading spout/bay and shed doors simplified, corrugated metal pale
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Stepped-gable wood-plank elevator core+sheds with loft windows and unloading sheds matches photo form. Identity risk dominates.
Regression/detail check: Loft windows regular single, sheds present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: assumptive identity_held (score 14.4, 25.6m); loading spout/bay and shed doors simplified, corrugated metal pale
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (deepened corrugated metal, stepped spout, enlarged loading bay and shed doors, ribs). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
