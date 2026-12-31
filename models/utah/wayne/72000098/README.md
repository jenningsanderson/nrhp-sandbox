---
nrhp_ref: 72000098
name: Fruita Schoolhouse
state: utah
county: wayne
city: Fruita
address: Capitol Reef National Park on UT 24
gers_id: 10aba0b7-9c85-46a8-990d-d8a12396cfcf
overture_version: 1
status: held
lon: -111.24816742
lat: 38.28811524
eave_height_m: 2.75
total_height_m: 4.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000098
anchor:
  lon: -111.24816742
  lat: 38.28811524
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da33f048e1cf5bc07b42c06be12443409e4319aae2cf5bc02d2faf12e224434074379902e3cf5bc0d5d57844e0244340b02770a1e1cf5bc0b7a8609edf244340da33f048e1cf5bc07b42c06be1244340
  bbox:
  - -111.2482306
  - 38.2880743
  - -111.2481253
  - 38.2881492
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 72000098 — Fruita Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Fruita Schoolhouse (1896), north side UT-24, Fruita, Capitol Reef. Section 7 + Photo p.1 viewed. One-story one-room squared-log building 17x20ft, Wingate sandstone masonry foundation, lime-mortar chinking (neat front/south, wider sides/rear), gabled ends + shingled roof (replaced sod, pre-WWI), pine fascia/soffit, pedimented window/door heads with brackets/diamond escutcheon, front door + 2 front windows in photo, brick flue ~2ft above ridge.

## Match decision

Identity-held: named candidate 'Historic Fruita School' 48.8m2 9.2x8.3m, name-sim 0.65, 187.2m from NRHP point (point offset in Fruita cluster); name+size convergence (17x20ft=32m2 + eaves/foundation trace), nearer unnamed 4b79c121 33m2 136m south rejected (no name, south of highway cluster). Anchor unverified.
Anchor = footprint ring vertex-mean (-111.24816742, 38.28811524), never the NRHP
point [-111.24656357899994, 38.28747314700007]. Footprint 48.8 m2, dist 187.2 m,
score 16.2, sources ['OpenStreetMap'], name 'Historic Fruita School'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 2.9 m, total 4.6 m. Eave 2.9/ridge 4.6m from photo + 17x20ft plan; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Shrunk walls to documented 17x20 ft plan centred in named trace (trace = eaves/foundation extent), low sandstone foundation replacing oversized plinth, lower ridge (eave 2.75/ridge 4.15 m), pedimented heads with diamond escutcheon over front door/windows, invented side windows deleted (one rear window retained, unseen), dark squared-log walls with lime chinking bands (clapboard texture removed), slim brick flue ~2 ft over ridge. Regression/detail: front door+2 windows rhythm retained, regular openings. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 72000098 Fruita Schoolhouse (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint-fit: 2/5

Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Plan is far too large and too square for the documented 17x20 ft (5.2x6.1 m) one-room schoolhouse: the 9.2x8.3 m trace is only inset ~0.6-0.7 m, leaving a ~7.9x7.2 m block on an oversized plinth slab.
footprintProblem: too-big

## Critique

- Gabled one-story massing and front door + two front windows are present, but roof pitch/ridge height read too tall for the low log box in the photo, and extra rear/side windows are invented beyond the evidence.
- Pedimented window/door heads with brackets and diamond escutcheon — the building's distinguishing trim — are absent; instead generic eave brackets were added.
- Squared-log walls with lime chinking are rendered as pale clapboard-textured walls with thin bands; colour is washed-out tan, not dark weathered log, and the Wingate sandstone foundation became a pale slab extending well beyond the walls.
- Brick flue is an oversized dark block offset on the ridge rather than a slim flue ~2 ft above ridge.

## Fix instructions (next round)

- Shrink walls to the documented 17x20 ft plan centred/anchored in the named trace (or re-match); do not fill the 48.8 m2 footprint. Remove/reduce the plinth to a low sandstone foundation course.
- Lower ridge toward photo proportion, add pedimented heads with brackets/diamond escutcheon over front door/windows, delete or evidence-justify rear/side windows.
- Use dark squared-log material with light chinking bands; slim the brick flue and centre it as photographed.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Roof still reads too steep/tall with excessive gable overhang over the now-correct 17x20 ft plan, and the pedimented heads/diamond escutcheon remain token caps barely legible in render.
footprintProblem: unsure-match

- Plan, front door + two front windows, dark squared logs with lime chinking, low foundation and slim flue now match Section 7/photo much better; one undocumented rear window and a double-glazed-looking front door remain.
- Foundation is still a pale slab extending beyond the walls rather than Wingate sandstone masonry; roof is a flat dark plane with no shingle read. Identity still rests on the named trace 187.2 m from the NRHP point, anchor unverified.

Regression check: Stage-3 to stage-5: clear improvement (oversized pale block/plinth and side windows gone, no window-regularity regression); front rhythm retained. No new complexity without evidence beyond the retained rear window/steps.
