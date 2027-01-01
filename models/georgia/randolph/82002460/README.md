---
nrhp_ref: '82002460'
name: Henderson, Fletcher, House
state: georgia
county: randolph
city: Cuthbert
address: 1016 Andrew St.
gers_id: 938f3410-4b80-4713-89a4-22dfb8e1c9d7
overture_version: 4
status: finished
held_reason: null
lon: -84.79532078
lat: 31.76367595
eave_height_m: 3.9
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002460
sculpt: sculpt.py
anchor:
  lon: -84.79532078
  lat: 31.76367595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000013549e8ae53255c071708edf80c33f4031afc854e63255c03be702f280c33f407e912b50e63255c0a535615683c33f406c2002b3e73255c0bda5417683c33f408379d9c0e73255c0fc9353967cc33f40ae2f6d93e53255c0432cac657cc33f4013549e8ae53255c071708edf80c33f40
  bbox:
  - -84.7953951
  - 31.7636169
  - -84.7952601
  - 31.7637247
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 7ea453e9-37c2-4583-896e-1bcd7c5c23ed
  judge_agent: af25f5ea-612d-480f-9311-b79bd9ebb779
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002460 — Henderson, Fletcher, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge. Stage-3 judge (JUDGE.md): 3.60 PASS, largest discrepancy: main roof read hipped/pyramidal not clear tin gable with eave returns; porch screening absent.

## Evidence

1888 Fletcher Henderson House, Cuthbert: one-story Victorian balloon-frame weatherboard dwelling, tin-covered gabled roof with plain cornice/eave returns, stuccoed stone-pier foundation infilled with cinder block, stuccoed-brick chimneys (one exterior, one interior, plus rear cinder-block/brick exterior chimney), five-bay front facade protected by full-length shed porch (altered: poured-concrete foundation, metal columns), central doorway with two-light transom flanked by two floor-length 6/6 double-hung sash windows with shutters each side, beaded tongue-and-groove siding around openings, originally L-shaped, c.1895 ell + 1920 kitchen/screened porch + 1925 bathroom making it square in plan. Photo 1 viewed: front+side facing SE, front faces west, exterior chimney on north gable end, screened porch.

## Match decision

Chosen score 36.3 (>=34), dist 3.7 m, area 127.4 m2, margin only 5.7 over 177.6 m2 northern neighbour (rejected: text says c.1970 ranch houses are north/west, similar house south; chosen 12.8x11.9 m square fits 'now square in shape'). Identity confidence moderate - small margin flagged.
Chosen GERS `938f3410-4b80-4713-89a4-22dfb8e1c9d7` v4, score 36.3, dist 3.7 m,
area 127.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-84.79532078, 31.76367595), never the NRHP point
(-84.79528308199997, 31.763749661000077).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses/roof/towers as documented (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/cupola/spire/signage as documented;
   lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): gable steepened (ridge 6.9→7.4 m) with tighter overhang, plain cornice band + eave-return blocks at gable-end front corners, screened-porch panels added between porch columns.
   Regression check vs stage-3: change is targeted at the discrepancy only; window/bay regularity preserved, no complexity without evidence.

Eave 3.9 m / total 7.4 m from one-story form + photo proportion; Overture height 4.53 m between eave and ridge.
Gaps/inference: Porch modelled beyond footprint west as documented; paint colour inferred light from B/W photo; side/rear window counts from photo/text rhythm; screened porch shown as columns+deck+screen panels (stage-5).

## Judge reviews

# Judge review - 82002460 (Georgia j-ga1, independent judge, local only)

Scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: main roof reads hipped/pyramidal in render rather than a clear tin gable with eave returns, and porch screening is absent
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga1 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

One-story weatherboard house, five-bay west front with central door/transom flanked by two floor-length windows each side with shutters, full-length shed porch on metal columns, exterior north-gable chimney plus interior/rear chimneys, and square plan after ell additions all match Section 7 and Photo 1. Light weatherboard and pale tin roof palette are correct inferences from B/W photo. Footprint score 36.3 with small 5.7 margin over northern neighbour is flagged in README; square 12.8x11.9 m plan and text on ranch houses north/west support the choice, so identity is acceptable but not high-confidence.
Regression/detail check: five-bay rhythm regular, shutters aligned, chimneys three as documented, no dormers/signage invented; porch columns regular. Roof legibility is the main fix if iterated.

## Re-judge (Georgia rj-ga1, separate independent judge, local only)

Final scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: main roof still reads pyramidal/hipped in isometric render rather than a clear tin gable, though stage-5 steepening, cornice/eave-return blocks and screened-porch panels landed
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Re-read Section 7, viewed cache-ga1 Photos 1 and 3 and fresh stage-5 render vs stage-3; candidate.gltf = rounds/stage-5.gltf. One-story weatherboard square-plan house, five-bay front with central door/transom and floor-length shuttered windows, full-length shed porch, and three chimneys including exterior gable chimney match text/photos; light weatherboard/pale tin palette correct. Footprint score 36.3 with small margin remains flagged in README; square plan and neighbouring-house text support the choice.
Regression/detail check: five-bay rhythm and shutters regular, porch screen panels added between columns, chimneys three as documented, no dormers/signage invented; no regression vs stage-3. Sculpt.py not edited.
