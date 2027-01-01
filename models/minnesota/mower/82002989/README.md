---
nrhp_ref: '82002989'
name: Cook-Hormel House
state: minnesota
county: mower
city: Austin
address: 208 4th Ave., NW
gers_id: 1399a667-29b0-4f1e-a128-debacbaf1933
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.994152125
lat: 43.6710134
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002989.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002989.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002989
sculpt: sculpt.py
anchor:
  lon: -92.994152125
  lat: 43.6710134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b360e28fa23f57c0f094c448e5d54540d7c39789a23f57c09ea2d92be2d5454044ff5fd09d3f57c09298fb3fe2d54540ebfb15d79d3f57c0e48ae65ce5d54540b360e28fa23f57c0f094c448e5d54540
  bbox:
  - -92.994297
  - 43.6709647
  - -92.9940072
  - 43.6710621
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 1.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002989 — Cook-Hormel House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1871 Italianate red-brick house remodelled 1902 Neoclassical: two-story Ionic portico with pediment/oval vent, intersecting gables replacing hip, multi-bracketed cornice retained, segmental-arched double-hung windows, stucco over brick, one-story SE enclosed sunroom porch, bay extensions, arched entry. Photo viewed.

## Match decision

Candidate score38.7 dist1.3m area245m2, margin10.9; rambling outline includes porches/bays. Identity confident.
Chosen GERS `1399a667-29b0-4f1e-a128-debacbaf1933` v4, score 38.7, dist 1.3 m, area 245.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.994152125, 43.6710134), never the NRHP point [-92.99409020699994, 43.67107269400003].
Frame 23.22×10.5 m at 180.65°, front at +v, centre offset (-0.0, -0.0).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.8, 0.74, 0.64, 1], roof [0.25, 0.24, 0.23, 1], accent [0.92, 0.9, 0.84, 1], texture stucco.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 82002989 Cook-Hormel House

Scores: 3/1/3/4/3 = 2.80
Verdict: HELD
Largest discrepancy: side windows float detached outside the modelled walls in the render (opening frame wider than house block)
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: stuccoed Italianate/Neoclassical house, two-story Ionic portico with pediment/oval vent, intersecting gables, bracketed cornice, segmental-arched windows, SE enclosed sunroom. Portico columns/pediment, gables, sunroom and stucco palette are present, but numerous side arched windows render floating in air beside the house — a geometry placement failure that dominates any elevation. Bay extensions are not readable.

Regression/detail check: Regression/detail check fails: openings must sit in walls; regular arched windows are correct in type but misplaced. Silhouette portico/chimney fine, floating windows are not a silhouette detail but a defect to fix first.
