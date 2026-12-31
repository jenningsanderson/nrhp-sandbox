---
nrhp_ref: '100008581'
name: Scottsdale North
state: arizona
county: maricopa
city: Scottsdale
address: 5600-5682 North Scottsdale Rd.
gers_id: 5a0637ff-4e30-4951-8bb2-0c188e486589
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.92740606
lat: 33.45240153
eave_height_m: 6.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008581
sculpt: sculpt.py
anchor:
  lon: -111.92740606
  lat: 33.45240153
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002d0000007311df8959fb5bc028397183ebb9404002e3cfa659fb5bc08878358af6b94040b3846ba45bfb5bc0a6bff27bf6b940403607639f5bfb5bc02abeeb7df4b940401331804b5bfb5bc0e8fc6f80f4b9404019366f415bfb5bc0ba9ee8baf0b94040196481655bfb5bc026df11baf0b94040c56526625bfb5bc0d9470268efb94040c537143e5bfb5bc003c7af69efb9404054dbf2365bfb5bc0c26dc89aecb940400256fd005afb5bc028a902a4ecb9404079b70dfe59fb5bc04cb32f8febb940403161342b5bfb5bc07c37cc86ebb94040a8c244285bfb5bc0e7076465eab940409cb8663c5bfb5bc052488d64eab940408a7b87365bfb5bc0f45f3134e8b94040e983c0255bfb5bc0891f0835e8b9404060e5d0225bfb5bc0a8f63306e7b9404013d55b035bfb5bc03cb60a07e7b940407e1585025bfb5bc0a2670ea4e6b9404001c68e215bfb5bc00da837a3e6b940406c06b8205bfb5bc0cc5c8539e6b94040d1fcd6f35afb5bc0611c5c3ae6b940403d3d00f35afb5bc0d80a3fdde5b940409cd20b885afb5bc09649c3dfe5b940401f5503835afb5bc097c5c4e6e3b94040f5ec5e935afb5bc097c5c4e6e3b9404037aeda905afb5bc0d944c1e7e2b940401f0d4c135bfb5bc0864666e4e2b94040c0ed09125bfb5bc0ebf76981e2b9404013036e275bfb5bc057389380e2b940407e4397265bfb5bc0151bf33ae2b94040f58d9e115bfb5bc0aadac93be2b94040966e5c105bfb5bc0390b7bdae1b9404025d0bb0c5afb5bc075c707e2e1b940409010e50b5afb5bc03fe257ace1b94040376c5b9459fb5bc092e0b2afe1b9404061eb089659fb5bc0030c2659e2b94040a350604b59fb5bc02d8bd35ae2b940408b0e924f59fb5bc00e3edef5e3b9404002ccc69459fb5bc050ff59f3e3b940407f49cf9959fb5bc0d80a3fdde5b940409dd843fb58fb5bc0c0c870e1e5b940404af1f10959fb5bc07c37cc86ebb940407311df8959fb5bc028397183ebb94040
  bbox:
  - -111.9274684
  - 33.4521995
  - -111.927306
  - 33.4528363
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008581 — Scottsdale North

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Scottsdale North 1969 Sonoran row-house townhouses, 39 units in 6 attached buildings; stucco textured as adobe, tall narrow windows with iron grilles, recessed central entries with wrought-iron gates, flat roofs with corbel/cornice rooflines, lower set-back garages (city nomination PDF in cache, Section 7 read). Chosen footprint is one 70m row building; tiny nearest footprint rejected as entry/garage fragment.

## Match decision

Chosen GERS `5a0637ff-4e30-4951-8bb2-0c188e486589` v1, score 67.0, dist 3.0 m,
area 666.8 m². score 67 dist 3.0m polygon-overlap 1.00; nearest 51m2 fragment rejected by size, main row chosen; complex: 1 of 6 buildings
Anchor = footprint ring vertex-mean (-111.92740606, 33.45240153), never the NRHP point [-111.9274758638115, 33.45259740930771].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 6.2 m / total 6.6 m. Palette wall [0.9, 0.84, 0.74, 1], roof [0.84, 0.8, 0.72, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): windows re-proportioned one tall-narrow light per floor, iron grille bars, recessed entries with wrought-iron gate bars/cheeks, garages inside footprint with door panels, east wall to footprint extent. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100008581 Scottsdale North

Scores: 3/2/2.5/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: one-of-six row building with 5.5m tall slit windows; iron grilles/gates and recessed entries absent
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
NPS stub but city nomination PDF in cache, Section 7 read per README: 1969 Sonoran row houses, 39 units/6 buildings, stucco adobe texture, tall narrow windows iron grilles, recessed entries wrought-iron gates, flat corbel/cornice roofs, lower garages. Renders; renderer ignores stucco TEXTURE, pale flat roofs.

## Critique
Massing: six alternating 3.4/6.2m segments exaggerate stepping along 70m row. Openings: 0.9m windows run 0.4 to h-0.7 (5.5m on tall segments) both faces plus centre door, bowtie, no grilles. Features: cornice bands and garage boxes, no gates/recess. Materials: pale stucco plausible. Footprint: complex 1-of-6 cap; garages overhang west fp, east wall shrinks ~2.3m.

## Regression / detail check
Regression/detail: segment rhythm regular but window height is regression vs tall-narrow evidence; pale inset flat-roof envelopes, garage boxes detached-looking opposite. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: one-of-six row building in a 39-unit complex; stepped segment heights and garage disposition remain simplified
footprintProblem: complex

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

5.5m slit windows fixed: tall-narrow windows one per floor, iron grille bars and wrought-iron gate bars coded in sculpt.py (barely legible at render scale), recessed entries, cornice bands, garages attached opposite, pale inset flat roofs, clean panels no bowtie, accent dark glass only. Complex 1-of-6 cap and exaggerated alternating 3.4/6.2m stepping keep it held. Stucco texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
