---
nrhp_ref: '71000218'
name: Loockerman Hall
state: delaware
county: kent
city: Dover
address: Delaware State College campus
gers_id: c29577ac-0164-4cec-b857-3a0cd53c1645
overture_version: 2
status: finished
lon: -75.54500408
lat: 39.18525414
eave_height_m: 7.9
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000218
anchor:
  lon: -75.54500408
  lat: 39.18525414
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000058e542e5dfe252c0b95d1e21b99743405d267964e2e252c01e6b4606b997434045cda156e2e252c0f0f219f5b5974340e091674de2e252c09238d0e8b3974340db5031cedfe252c0c2ea7e04b497434058e542e5dfe252c0b95d1e21b9974340
  bbox:
  - -75.5450679
  - 39.1851779
  - -75.54491
  - 39.1853372
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: d7afbbfd-a711-4b89-8432-617b90599456
  judge_agent: c5dcf4f0-eed5-4ceb-bfbb-49de42ad488d
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000218 — Loockerman Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Large brick Georgian plantation house c.1730, rectangular 40x50 ft, no early wings; dormers and porch are late additions planned for removal; stone beltcourse, moulded brick water-table, stone-trimmed basement windows, dentilled/modillioned cornice carried up gable slopes as pediments; ceilings 11.5/10.5 ft (Text Sec.7). Photos pp.1,3: boarded 5-bay east front with full porch, pedimented gable ends, two interior chimneys, rear door.

## Match decision

Top candidate chosen: point-in-footprint, name 'Lockerman Hall' (sim 0.97), score 114.1, dist 0. Footprint 17.3x13.3m includes east porch strip; main block modelled inside it. Porch/dormers modelled as photographed though nomination planned their removal.
Chosen GERS c29577ac-0164-4cec-b857-3a0cd53c1645 v2, score 114.1, dist 0.0 m,
area 227.8 m2, Overture height 5.550277233123779, name 'Lockerman Hall',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.97 'Lockerman Hall'"]. NRHP point [-75.54499502299996, 39.18526065200007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54500408, 39.18525414), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: bays/doors/windows per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, cornices,
   chimneys/dormers/portico as documented.

Heights: eave 7.9 m, total 12.6 m. Eave 7.9m from documented ceiling heights + basement, ridge 11.6, chimneys 12.6; Overture height 5.55m is below eave, not used.
Uncertainties: unseen elevations follow documented bay rhythm; inferred
splits and any footprint problems are stated in the match decision and
sculpt.py docstring. Status held pending independent judge.

Stage 5 (fix, HELD 3.30): porch shed roof rebuilt (finer shed panel step, less overhang) so it renders as a coherent shingled shed instead of a malformed white triangle; long front/rear walls built in bay-width panels and roof panelised (gable_panel_step=2.0) so all five regular front upper bays render, incl. right-hand bays; added arched-bracket porch spandrel (brackets along column line, photo p.1), stone-trimmed basement windows on front, and larger dormers aligned to bays 2-4. Render checked: porch roof, brackets, dormers and full five-bay front visible; minor painter-sort window artefacts remain in the iso render only. Regression: no new massing, window regularity restored.

## Judge reviews

# Judge — 71000218 Loockerman Hall (separate critical judge, KJ2 retry)
Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Porch shed roof renders as a malformed white triangle and the east front's right-hand upper bays are blank/missing in the render, against the photographed regular five-bay front with arched-bracket porch.
footprintProblem: none
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Rectangular brick Georgian block, gable roof, two interior chimneys, dormers and full porch are present, with belt course/water-table/cornice bands and brick palette. But roof/eave are tall and steep versus photos, dormers are small, pedimented gable cornice and porch arches are absent, basement windows are not modelled, and front-bay regularity fails in the render (regression/detail check). Identity: confident — point-in-footprint, Overture name 'Lockerman Hall' sim 0.97, footprint includes porch strip and main block sits inside it; documented 40x50 ft vs modelled approx. 16.2x11.1 m main block is only approximate.

## Re-judge stage 5 (KR5, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Roof remains tall/steep vs photos and pedimented gable cornice is still absent (bands only); some front windows show painter-sort artefacts in iso render.
footprintProblem: none

Justification: Stage-5 fix verified in candidate (=stage-5.gltf) render, sculpt.py and photos pp.1/3: porch shed roof now renders as a coherent shingled shed (no malformed white triangle), arched-bracket spandrel added along column line, stone-trimmed basement windows added, dormers enlarged and bay-aligned (bays 2-4), and all five regular front upper bays are present in code/panelised walls. Brick palette/texture, belt course/water-table/cornice bands, two interior chimneys retained; no massing regression. Remaining faults (steep roof, missing pediment return, small brackets, approx. 16.2x11.1 m block vs documented 40x50 ft) keep scores at 3.5 rather than higher. Identity confident: point-in-footprint, Overture name 'Lockerman Hall' sim 0.97, footprint includes porch strip.
