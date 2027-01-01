---
nrhp_ref: '01000207'
name: Simmons, Louis B., House
state: oklahoma
county: stephens
city: Duncan
address: 401 N. 9th ST.
gers_id: cec1775e-cd2f-4490-80f3-3e7bdda3b0e0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix, awaiting re-judge; identity_held assumptive nearest
lon: -97.95799345
lat: 34.50657046
eave_height_m: 3.7
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000207
sculpt: sculpt.py
anchor:
  lon: -97.95799345
  lat: 34.50657046
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000065935742527d58c00f69af99d7404140fadf00e9517d58c0c16f438cd74041401855d0fe517d58c057355200d6404140d82c978d4e7d58c0e637f17ad54041402b14e97e4e7d58c0c832b385d640414055ad3bcc4d7d58c02d40db6ad64041402c1785b84d7d58c06ecd0cd1d7404140c6c1a5634e7d58c074000eebd740414061866b5a4e7d58c0fc6d4f90d84041407dbe1c2c527d58c04f24f323d940414065935742527d58c00f69af99d7404140
  bbox:
  - -97.9581457
  - 34.5065149
  - -97.9578687
  - 34.5066266
publishable: false
footprint_problem: too-big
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
    iteration continues; stage-5 fix, awaiting re-judge; identity_held assumptive
    nearest
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000207 — Simmons, Louis B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3/2.5/3/3.5/2.5 = 2.90 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (nomination description read; Photos PDF viewed, cache-ok3-2)

c.1922 one-story Spanish Eclectic, 40x62 ft incl. west L projection, flat parapetted castellated roof, stucco walls, strip/multi-light windows west/south/east, red tile pent (visor) roofs, massive east entry porch on heavy octagonal wood columns raised five steps, symmetrical east elevation central entrance, internal central chimney, patio. Photo viewed: low stucco mass, tile pent, strip windows.

## Match decision

Chosen GERS `cec1775e-cd2f-4490-80f3-3e7bdda3b0e0` v4, score 28.7, dist 11.3 m,
area 231.6 m², sources Microsoft ML Buildings. Score 28.7 dist 11.3 m area 232 m2, margin 28.0 over next; bbox 25.2x10.5 m vs 18.9x12.2 m incl. vault projection; nearest <=25 m assumptive, identity_held.
Anchor = footprint ring vertex-mean (-97.95799345, 34.50657046), never the NRHP point
(-97.95783148099997, 34.50644349300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -5.2°,
   u -14.0..11.2 m, v -5.5..5.0 m), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

4. Judge gate (stage 4): 3/2.5/3/3.5/2.5 = 2.90 HELD — largest discrepancy: identity_held assumptive nearest; bbox 25.2x10.5 m vs 40x62 ft incl. L projection, and flat castellated parapet reads as full red-tile hipped roof with odd roof-edge blocks.
5. Fix round (stage 5): length constrained to documented 62 ft incl. L projection; flat stucco parapet with reduced castellations (tile only as sloped pent visors + porch roof), symmetrical east front on wall plane, heavy porch columns; identity_held unchanged. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 3.7 m / total 4.6 m from nomination
description and photo proportion. Palette wall [0.86, 0.8, 0.7, 1] roof [0.62, 0.34, 0.24, 1]
accent [0.35, 0.3, 0.26, 1], texture stucco. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 01000207 Simmons, Louis B., House
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-2 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest; bbox 25.2x10.5 m vs 40x62 ft incl. L projection, and flat castellated parapet reads as full red-tile hipped roof with odd roof-edge blocks.
footprintProblem: too-big
Critique: One-story Spanish Eclectic stucco massing, red tile pent roofs, east entry porch on heavy columns and strip windows coded; symmetrical east elevation/patio weak.
Regression/detail check: Openings regular where present; castellations over-read as roof blocks, no spurious spire.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held and too-big footprint unchanged; flat castellated parapet/tile pent visors now correct, patio weak.
footprintProblem: too-big
