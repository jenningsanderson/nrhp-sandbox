---
nrhp_ref: 80000286
name: Lane, Edward H., House
state: new-hampshire
county: grafton
city: Littleton
address: 16 Cottage St.
gers_id: 48278692-07d3-4d37-b8f0-59b420450ead
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-1): assumptive nearest 14.1m Queen Anne
  main block only, ell/barn schematic beyond footprint, named Lane House apartments
  rejected wrong identity, footprint fit 2 (JUDGE)'
lon: -71.7666888
lat: 44.305179
eave_height_m: 7.2
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000286
sculpt: sculpt.py
anchor:
  lon: -71.7666888
  lat: 44.305179
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb57f7d912f151c03f428303102746402cb7b41a12f151c0ed1b4e4f0e27464016c3d50110f151c0ce2a7d3210274640a46318c110f151c02151b2e611274640bb57f7d912f151c03f42830310274640
  bbox:
  - -71.7667756
  - 44.3051242
  - -71.766602
  - 44.3052338
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (grafton-1): assumptive nearest 14.1m
    Queen Anne main block only, ell/barn schematic beyond footprint, named Lane House
    apartments rejected wrong identity, footprint fit 2 (JUDGE)'
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000286 — Lane, Edward H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Connected complex: Greek Revival/Cape ell east, larger late-19c Queen Anne 2.5-story hipped-roof addition facing Cottage St, porch S+W elevations pedimented entries fishscale tympanums turned balustrade, 2 bay windows flanking projecting central tower above porch (enclosed porch small-pane, bracketed hipped tower windows 3 sides), double front doors, Queen Anne sash, bracketed cornice/frieze, dormer S pitch, 2 chimneys. Photo (W+S facades): tower SW, wraparound porch, bay windows, cape ell right.

## Match decision

Chosen nearest 48278692 14.1m 82.6m2 12x6.8m = Queen Anne main block scale. REJECTED named 'Lane House' apartments d66cea52/44375561 (43 Cottage St senior housing, 1390/458m2, W across street) and a6630293 merged northern complex. Ell/wing/barn east are separate/absent footprints - complex truncated, identity_held.
Chosen GERS `48278692-07d3-4d37-b8f0-59b420450ead` v2, score 25.9, dist 14.1 m,
area 82.6 m², name None, sources OpenStreetMap.
Identity: assumptive identity_held (nearest 14.1m; main Queen Anne block only, ell/barn not in footprint).
Anchor = footprint ring vertex-mean (-71.7666888, 44.3051790), never the NRHP point
(-71.76689998199998, 44.30508073400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 32°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): square pyramidal tower replaced with conical turret (windows 3 sides, both floors); projecting bay windows added flanking the turret above the porch; Cape ell modelled east and barn beyond it (separate/absent footprints, offsets schematic; identity still held); porch pediment over entry added. Regression check: main-block sash rhythm regular, bays symmetric about turret.

Heights eave 7.2 m / total 12.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000286 Lane, Edward H., House
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Only the Queen Anne block is modelled; Cape ell/barn missing and flanking bay windows absent.
footprintProblem: complex
Hipped 2.5-story main block, wraparound porch and central tower give partial silhouette.
Tower is square/pyramidal rather than the photo's conical turret; bay windows flanking it are flat/absent.
Porch pediments, fishscale tympanums and turned balustrade are simplified to slab/rail.
Assumptive nearest footprint truncates the connected complex; identity held.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Assumptive identity and schematic ell/barn offsets beyond the Queen Anne footprint remain unverified.
footprintProblem: complex
Clear improvement on prior 3.0: conical turret with 3-side windows, symmetric projecting bays flanking it, Cape ell, barn and porch pediment.
Sash rhythm regular, silhouette now Queen Anne; held on footprint/identity, not form.
