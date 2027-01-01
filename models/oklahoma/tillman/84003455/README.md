---
nrhp_ref: '84003455'
name: Tillman County Courthouse
state: oklahoma
county: tillman
city: Frederick
address: Gladstone and Main Sts.
gers_id: 0b3608ac-ca17-45d8-9ff0-9d9c31d88cf4
overture_version: 1
status: finished
held_reason: null
lon: -99.01769104
lat: 34.39148543
eave_height_m: 11.5
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003455
sculpt: sculpt.py
anchor:
  lon: -99.01769104
  lat: 34.39148543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000657be35a23c158c08c529d691d324140b8bbbd5a24c158c0b5d14a6b1d324140ff98316024c158c08a6bc6b3153241406d61cc4c1fc158c0b9ef62ab15324140f0e3c3471fc158c0509610621d324140fb743c6620c158c00fd594641d32414084b46be720c158c09d75d7231e32414090bbad9921c158c02659e25c1e324140b9f2a32b22c158c03e9bb0581e3241405fa7a2c222c158c08b38f81d1e324140657be35a23c158c08c529d691d324140
  bbox:
  - -99.0178452
  - 34.3912863
  - -99.0175342
  - 34.3915516
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003455 — Tillman County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: stage-3 judge 3.5/3/3/3.5/3.5 = 3.30 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence

1921 three-story concrete-slab courthouse resembling dressed stone, rusticated first floor, curved north main wall projecting ~15ft, projecting cornice flat roof, south triple doorways with triangular pediments/scrolled brackets, single door other sides, Tuscan columns/pilasters between 2nd/3rd floor bays, six pilasters on curved wall, 1/1 windows, frieze inscription south (lettering not modelled). Photos front viewed.

## Match decision

Chosen GERS `0b3608ac-ca17-45d8-9ff0-9d9c31d88cf4` v1, score 35.7, dist 29.3 m,
area 778.9 m², sources ['OpenStreetMap'], evidence ["name-sim 1.00 'Tillman County Courthouse'"]. exact-name candidate score 35.7 dist29.3 margin19.0; curved north wall in outline confirms identity; margin 19.0 over next candidate score 16.7.
Anchor = footprint ring vertex-mean (-99.01769104, 34.39148543), never the NRHP point [-99.01721540499994, 34.39139671100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.5×29.8 m block on footprint axes (u at 182.0°, front at +v, centre offset 0.2,7.59), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/columns, chimneys/dormers/sign panels as documented; lettering not modelled.

4. Judge gate (stage 4): 3.5/3/3/3.5/3.5 = 3.30 HELD — largest discrepancy: curved north main wall projecting ~15 ft is flattened in render and Tuscan columns/pilasters between bays do not read.
5. Fix round (stage 5): curved north wall built from footprint arc polygon with chord-bay windows + six pilasters; south triple doors with pediments/brackets, rusticated first-floor bands, Tuscan pilasters south/sides, frieze panel. Regression check vs
   stage 3: openings regular/on wall planes, no complexity without evidence;
   identity/footprint flags above unchanged unless stated.

Heights eave 11.5 m / total 12.3 m from story count, nomination dimensions and
photo proportion. Palette wall [0.72, 0.66, 0.55, 1], roof [0.45, 0.44, 0.42, 1], accent [0.3, 0.28, 0.25, 1], texture ashlar.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos used as labelled above.

## Judge reviews

# Judge — 84003455 Tillman County Courthouse
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-1 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: curved north main wall projecting ~15 ft is flattened in render and Tuscan columns/pilasters between bays do not read.
footprintProblem: none
Critique: Three-story concrete/stone massing, flat cornice roof, regular 1/1 bays and exact-name footprint with curved outline confirm identity; rusticated first floor and pedimented south doorways thin.
Regression/detail check: Bay rhythm regular; no spurious dormers/spire, frieze lettering absent.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: curved north wall/pilasters now built from footprint arc; frieze lettering absent.
footprintProblem: none
