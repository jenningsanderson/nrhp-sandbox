---
nrhp_ref: '85001599'
name: Westfall Place
state: west-virginia
county: hardy
city: Moorefield
address: US 220
gers_id: bc49c80a-b824-4c32-a047-3deff27c69aa
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -79.00069593333333
lat: 39.017180266666664
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001599
anchor:
  lon: -79.00069593333333
  lat: 39.017180266666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e9c946310ac053c0abc5f18d328243406661f48109c053c04c05700e328243403d13f5dd08c053c03375b22f34824340181a99910bc053c0087a032736824340c45dbd8a0cc053c0f21593ed32824340e1b54b1b0ec053c045847f11348243403455e69c0ec053c0049b296332824340f4fe9a070bc053c03be86dc72f824340e9c946310ac053c0abc5f18d32824340
  bbox:
  - -79.0008919
  - 39.0170831
  - -79.0005412
  - 39.0172776
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001599 — Westfall Place

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage 4 = independent judge gate, no geometry change; stage-5 = candidate, held pending independent re-judge).

## Evidence

Inventory: c.1860 brick all-stretcher front, stone foundation, standing-seam metal, Greek Revival trabeated entrance temple-form porch, multiple rooflines/extensions several periods, windows removed some. Footprint 303m2 irregular; model main 2-story block + lower side extension, bays inferred 5, labelled.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/85001599-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 37.9, dist 2.1m, area 303.7m2, name None, evidence ['dist 2.1m']; flag: multiple extensions; bays inferred.
Anchor = footprint ring vertex-mean (-79.00069593333333, 39.017180266666664), never the NRHP point [-79.00060404299995, 39.017140864000055].
Footprint 303.7 m2, dist 2.1 m, score 37.9, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.0 m. 2 stories Greek Revival + gable.
No Mapillary used. Fixer did not judge; held pending independent re-judge.

4. Judge gate: independent judge HELD, mean 3.10 (3.0/3.0/3.0/4.0/2.5); largest discrepancy: multiple rooflines/extensions of several periods swallowed by one large gable/hip-like roof; temple-form porch small and offset, bays inferred
5. Stage-5 fix: Multiple rooflines differentiated into three stepped volumes (main Greek Revival block, lower cross-gable extension, lowest side extension, junction pier); temple-form porch enlarged, centred on the door, raised deck with balustrade, pediment + entablature, transom; Greek Revival frieze band. Bays still inferred, footprint partial - held.

## Stage-5 fix (fixer did not judge)

Multiple rooflines differentiated into three stepped volumes (main Greek Revival block, lower cross-gable extension, lowest side extension, junction pier); temple-form porch enlarged, centred on the door, raised deck with balustrade, pediment + entablature, transom; Greek Revival frieze band. Bays still inferred, footprint partial - held.

`candidate.gltf` = `rounds/stage-5.gltf` (hash-verified); `render.png` rebuilt from the stage-5 candidate. Status remains **held** pending independent re-judge - no self-judge, no score claimed for the fix.

## Judge reviews

# Independent Judge — 85001599 Westfall Place

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Two-story brick Greek Revival block and lower side extension present; irregular 303m2 footprint only partly differentiated.

Final scores: 3/3/3/4/2.5 = 3.10
Verdict: HELD
Largest discrepancy: multiple rooflines/extensions of several periods swallowed by one large gable/hip-like roof; temple-form porch small and offset, bays inferred
footprintProblem: partial
