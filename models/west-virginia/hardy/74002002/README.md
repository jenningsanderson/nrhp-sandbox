---
nrhp_ref: '74002002'
name: Old Hardy County Courthouse
state: west-virginia
county: hardy
city: Moorefield
address: Winchester Ave. and Elm St.
gers_id: 41d711a5-7213-4c9d-966d-663fea6fc508
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -78.96786557142858
lat: 39.061862000000005
eave_height_m: 7.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002002
anchor:
  lon: -78.96786557142858
  lat: 39.061862000000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000038d7d589f0bd53c021b88086ed87434018cc5f21f3bd53c0f205d26aed874340ef35a90df3bd53c0537cd7fbe887434073a7cf69f1bd53c08933750de98743406786e86bf1bd53c01173a48ee9874340cc7fa378f0bd53c00b6eb598e987434038d7d589f0bd53c021b88086ed874340
  bbox:
  - -78.9679645
  - 39.0617976
  - -78.9678022
  - 39.0619362
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74002002 — Old Hardy County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage 4 = independent judge gate, no geometry change; stage-5 = candidate, held pending independent re-judge).

## Evidence

Section7: 1792-93 brick 18in walls stone foundation approx 25x50ft, courtroom, arched brick passageway to courtyard, gabled roof belfry with bell, Flemish bond; c.1833 two-story brick addition 50x25ft stretcher, ~6ft from courthouse, slightly upturned gable, porch c.1902 Elm/Winchester, painted white. Candidates split sections; top 196m2 merged L - flag merged; model two sections + belfry within top footprint.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/74002002-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 34.3, dist 5.7m, area 196.1m2, name None, evidence ['dist 5.7m']; flag: merged two sections; candidates 2/3 are single sections.
Anchor = footprint ring vertex-mean (-78.96786557142858, 39.061862000000005), never the NRHP point [-78.96778781999996, 39.06198438800004].
Footprint 196.1 m2, dist 5.7 m, score 34.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.0 m, total 12.0 m. 2 stories + gable + belfry.
No Mapillary used. Fixer did not judge; held pending independent re-judge.

4. Judge gate: independent judge HELD, mean 3.00 (3.5/2.5/3.0/3.5/2.5); largest discrepancy: arched brick passageway and c.1902 porch not readable, front elevation largely blank; ~6ft gap between 1792 courthouse and c.1833 addition closed in merged L footprint
5. Stage-5 fix: ~6 ft (1.85 m) gap reopened between the 1792 courthouse and c.1833 addition; arched brick passageway modelled recessed in the gap with arch panels on both faces; c.1902 porch built across the addition front; both fronts given two-story bays, doors and shutters; belfry enlarged with arched openings all faces and bell. Merged footprint - held.

## Stage-5 fix (fixer did not judge)

~6 ft (1.85 m) gap reopened between the 1792 courthouse and c.1833 addition; arched brick passageway modelled recessed in the gap with arch panels on both faces; c.1902 porch built across the addition front; both fronts given two-story bays, doors and shutters; belfry enlarged with arched openings all faces and bell. Merged footprint - held.

`candidate.gltf` = `rounds/stage-5.gltf` (hash-verified); `render.png` rebuilt from the stage-5 candidate. Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 74002002 Old Hardy County Courthouse

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Two white-painted brick gabled sections and belfry/cupola present, but openings and section separation fail documented form.

Final scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: arched brick passageway and c.1902 porch not readable, front elevation largely blank; ~6ft gap between 1792 courthouse and c.1833 addition closed in merged L footprint
footprintProblem: merged
