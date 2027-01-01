---
nrhp_ref: 82002306
name: St. Anthony's Roman Catholic Church
state: colorado
county: logan
city: Sterling
address: 329 S. 3rd St.
gers_id: 62ea0c30-2844-4244-bc55-44ee73206093
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.21044282
lat: 40.62055724
eave_height_m: 7.2
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002306
sculpt: sculpt.py
anchor:
  lon: -103.21044282
  lat: 40.62055724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f267d36c79cd59c0f86981e26c4f44401c63827577cd59c03a3135536b4f4440acb0749975cd59c0c6bfcfb8704f44404c15319177cd59c084f81b48724f4440f267d36c79cd59c0f86981e26c4f4440
  bbox:
  - -103.2105362
  - 40.6204628
  - -103.2103027
  - 40.6206751
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002306 — St. Anthony's Roman Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; footprint partial/fragment vs nave+towers. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Red brick church, gabled nave, flat-roof 2-story tower one side + 3-story pyramidal-roof tower other, compound round-arch main entrance, rose window light-brick arches, round-arch windows stone sills, corbelled gable. Photo1 viewed.

## Match decision

Chosen GERS `62ea0c30-2844-4244-bc55-44ee73206093` v4, candidate #0, score 37.7, dist 2.3 m,
area 236.5 m², name None, sources ['Microsoft ML Buildings'], evidence ['dist 2.3m'].
Footprint problem: footprint partial/fragment vs nave+towers.
Anchor = footprint ring vertex-mean (-103.21044282, 40.62055724), never the NRHP point [-103.21036543099996, 40.62049105800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24×14 m block on footprint axes (u at 152.1°,
   front at +v), gable roof, eave 7.2 m / total 12.5 m.
2. Openings/features: 3 front bays, 1 floor(s), arch windows, central door;
   features: tower,rose,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.52, 0.24, 0.18, 1] roof [0.3, 0.28, 0.28, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 82002306 St. Anthony's Roman Catholic Church

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 2 (mean 2.60)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: twin towers (flat-roof 2-story + pyramidal 3-story), rose window and compound-arch entrance absent/token; footprint partial vs nave+towers
footprintProblem: too-small
