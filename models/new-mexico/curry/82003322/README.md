---
nrhp_ref: '82003322'
name: Clovis Baptist Hospital
state: new-mexico
county: curry
city: Clovis
address: 515 Prince St.
gers_id: e5c322a6-983b-4cb8-b5ef-d9e2b204f47d
overture_version: 2
status: finished
held_reason: null
lon: -103.1960089
lat: 34.4033832
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003322
sculpt: sculpt.py
anchor:
  lon: -103.1960089
  lat: 34.4033832
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006c21c84189cc59c09413ed2aa43341406a9cf28d8dcc59c0f94e2734a43341405e7b0b908dcc59c0eaad26f49f3341406000e14389cc59c08572ecea9f3341406c21c84189cc59c09413ed2aa4334140
  bbox:
  - -103.1961403
  - 34.4033178
  - -103.1958775
  - 34.4034486
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003322 — Clovis Baptist Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

Two-story stuccoed hipped-roof hospital box, hollow clay tile, projecting flat-roof entry portico with square columns, double-leaf transommed door, ribbon windows and wide eaves.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `e5c322a6-983b-4cb8-b5ef-d9e2b204f47d` v2, score 38.5, dist 1.5 m, area 347.4 m², sources Esri Community Maps, Microsoft ML Buildings.

Score 38.5, 1.5 m; rectangular footprint fits hospital block.

Anchor = primary footprint ring vertex-mean (-103.1960089, 34.4033832), never the NRHP point
(-103.19615548099995, 34.40333476100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 7.4 m / total 10.0 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Entry portico is too small/low versus projecting flat-roof portico with square columns; ribbon windows/wide eaves weak.

Stage-5 changes: entry portico enlarged/projecting with flat roof, entablature, four square columns and wide steps; ribbon-window bands with mullions both floors/faces; wide eave band; regular end windows; white stucco, hipped roof kept. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: REGRESSION FIXED: oversized dark window bands removed entirely and replaced by individual 6/6 sash windows with pale frames and muntin grids on front, rear and both ends, separated by white stucco piers; portico columns/entablature/steps enlarged. No continuous band remains. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: none identified. Portico facade direction follows photos; interior subdivision not modelled.

## Judge reviews

None yet — awaiting independent judge.
