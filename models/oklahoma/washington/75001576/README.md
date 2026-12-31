---
nrhp_ref: '75001576'
name: Phillips, Frank and Jane, House
state: oklahoma
county: washington
city: Bartlesville
address: 1107 SE Cherokee Ave.
gers_id: daf535f7-c28f-4c34-bb38-00b0cf627e17
overture_version: 2
status: finished
held_reason: null
lon: -95.97562076
lat: 36.74207363
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001576
sculpt: sculpt.py
anchor:
  lon: -95.97562076
  lat: 36.74207363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008b8d791d71fe57c0324e8de1fb5e4240de8bd42071fe57c0aae683aff95e4240cd9948c46ffe57c0866cc5a3f95e424062591fc56ffe57c0b64c86e3f95e42402c5d667d6ffe57c0218dafe2f95e4240eb9bea7f6ffe57c062d8614cfa5e424033f55f8c6dfe57c03e5ea340fa5e424081d7c2876dfe57c017563bd4005f42400d24def071fe57c0e2708b9e005f42409cdec5fb71fe57c0bf72ce99fe5e42401fbde13e72fe57c0bf72ce99fe5e42403d1ba84272fe57c096f9580bfd5e424078f1d99571fe57c0debfc3fefc5e42404f722c9471fe57c055c84bedfb5e42408b8d791d71fe57c0324e8de1fb5e4240
  bbox:
  - -95.9757239
  - 36.7419934
  - -95.9754352
  - 36.7422128
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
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

# 75001576 — Phillips, Frank and Jane, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1908-09 Frank & Jane Phillips neoclassical home: brick/stone walls, stone foundation, terra-cotta roof, copper, large-scale 2.5-story, columned portico/porch (photo NE view), symmetrical bays, dormers. Photo viewed; Section 7 materials read, narrative in amendment summary.

## Match decision

Chosen GERS `daf535f7-c28f-4c34-bb38-00b0cf627e17` v2, score 90.0, dist 0.0 m,
area 516.5 m², Overture height 6.047492027282715, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 90 point-in + name 'Frank Phillips Home' area 516.5 margin 76.3; complex outline simplified to main block. Anchor = footprint ring vertex-mean (-95.97562076, 36.74207363), never the NRHP point [-95.97555751199997, 36.74212134000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.8×24.3 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): centre + rear dormers for symmetry, portico columns thickened with capitals/bases and deeper entablature, bay shutters, low side wings for complex outline. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 8.2 m / total 11.0 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 75001576 Phillips, Frank and Jane, House
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: complex outline simplified to main block; symmetrical bays/dormers sparse and portico thin vs NE photo.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 2.5-story brick/stone mass, terra-cotta hip roof, columned portico and chimneys present; name-matched footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: dormers/chimneys present; windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: complex outline simplified to main block with side wings; symmetrical dormers/portico now read.
footprintProblem: complex
