---
nrhp_ref: '98001480'
name: Whiting House
state: west-virginia
county: gilmer
city: Glenville
address: 301 E. Main St.
gers_id: 981cb929-b78f-48ff-8398-96bd15775866
overture_version: 1
status: finished
held_reason: null
lon: -80.8363202
lat: 38.93242223
eave_height_m: 8.6
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001480.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001480.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001480
anchor:
  lon: -80.8363202
  lat: 38.93242223
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c1841b3a873554c05c8d9191587743409dc2a5be873554c0d9243fe257774340f1506fa1863554c0ce6850d955774340e6c52ef6833554c0b4a4486359774340e0d4acd8843554c05496d7005b774340270e4526853554c06649809a5a7743403f085cb2853554c024ca83995b774340b594e299863554c05be37d665a774340204839f3863554c025123b095b77434091cfd0e4873554c00e32c9c859774340c1841b3a873554c05c8d919158774340
  bbox:
  - -80.8364193
  - 38.9323074
  - -80.8361793
  - 38.9324829
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001480 — Whiting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

Queen Anne brick 3-story + raised sandstone basement, red stretcher bond, hipped roof cross-gable plan, 4 cross-gable ends scalloped shingles each 3-part window, wide returns/entablature separating 2nd/3rd, conical tower 6 windows at front cross-gable junction 3 stories, 1-story asymmetrical front porch Tuscan columns, 2-story rear screened porch, 47+ 1/1 sash stone sills/lintels, 4 interior brick chimneys corbelled. Photo viewed front with conical tower + porch.

## Match decision

REASSIGNED: top candidate score 90 point-in-footprint is 793.7 m2 named 'First Baptist Church of Glenville' - wrong building. Chosen 2nd candidate 981cb929 score 45.9 dist 19.1 m name-sim 1.00 'Whiting House', 214.7 m2, house-sized. NRHP point evidently misplaced into church polygon. Flagged reassignment; judge verify.
Anchor = footprint ring vertex-mean (-80.8363202, 38.93242223),
never the NRHP point [-80.83645874999996, 38.93260913600005]. Footprint 214.7 m2,
dist 19.1 m, score 45.9, sources ['OpenStreetMap'],
name 'Whiting House'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 13.8 m. Eave 8.6/total 13.8 (conical tower) from 3 stories+photo; Overture height of wrong top candidate not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 3.00, re-judge pending, status held): fourth (west) cross-gable end added; all four gable ends scalloped-shingle (trim) with 3-part windows, front porch roof lowered/panelized clear of second-floor sash, regular 1/1 sash bays increased on all elevations plus basement sash, tower windows around 12-gon tower faces with stacked cone, segmented screened rear porch, porch balustrade, red-brick corbelled chimneys. Reassigned exact-name candidate retained.

## Stage 6

Stage 6 fix (re-judge 3.40 HELD, pending re-judge): regular 1/1 sash rebuilt as a counted set of 47 (front-left main 4 + front gable 5 + rear gable 6 + east/west gables 4+4 + side flanks 16 + rear flanks 8), none overlapping a cross-gable projection, plus four 3-part gable windows; tower projected clear of the main hip at the front cross-gable junction with pale scalloped-shingle drum, six drum windows (three on the front faces), tall sash on the three front faces, steep single cone with cornice ring and finial per the 1910/1998 photos; hip/cross-gable ridges lowered slightly so the cone dominates (total height 14.5 m). Rebuilt, rounds/stage-6.gltf == candidate.gltf, render.png regenerated from the front viewpoint and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.
