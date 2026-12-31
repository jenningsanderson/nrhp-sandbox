---
nrhp_ref: '82004900'
name: Chena Pump House
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: Chena Pump Rd.
gers_id: d0a1772c-c8ec-4535-a968-99934d18f193
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.88477077857144
lat: 64.83131956428572
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004900
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.88477077857144
  lat: 64.83131956428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000009524743c4b7c62c0f1f85168343550400a7778194f7c62c0267ca5e235355040f2c17cc34e7c62c0f0aa628536355040a59762584f7c62c0798e6dbe36355040bc4c5eae4f7c62c0af5fb01b36355040e5075339527c62c05ba3d4143735504049827005547c62c0aa3583ae33355040af923424537c62c0c8201c583335504061dee34c537c62c016a75a0b333550401855d0fe517c62c0ec866d8b323550408059ebd5517c62c069609ad832355040e1568b994e7c62c0a57e839b31355040ded8fd744d7c62c05d6a29c533355040f72004e44b7c62c0f876a62b333550409524743c4b7c62c0f1f8516834355040
  bbox:
  - -147.8852565
  - 64.8311528
  - -147.8841841
  - 64.8314869
publishable: false
---

# 82004900 - Chena Pump House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Original building 20ft wide x 108ft long, shallow gabled bay 8ft deep x 20ft wide projecting from middle of south side; simple gable roof length of building; five skylights spanned roof gable; corrugated siding; later north gabled entry + south flat-roof kitchen wing

## Match decision

tiny 19.9m2 candidate 0 at 19m rejected; named The Pump House Restaurant & Saloon candidate 1, 1000.9m2/50.9x40m at 154.5m, at published coords 64.831389,-147.884722 / 796 Chena Pump Rd: converted pump house in merged restaurant footprint, documented 20x108ft building modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 20x108ft gable block + south bay + entry/kitchen wings.
2. Openings: industrial windows, entry door.
3. Materials: corrugated siding/roof, five roof skylights.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.58, 0.56, 0.52, 1], roof [0.45, 0.44, 0.42, 1], accent [0.22, 0.24, 0.26, 1], texture metal. Eave 4.6m, total 7.6m.

## Gaps

- Merged restaurant footprint: documented pump house modeled inside, position provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

South bay rebuilt as documented 8×20 ft shallow-gabled projection with openings; five skylights flush at ridge with trim frames; blank slab replaced by kitchen wing with windows/door/shed roof. Documented 20×108 ft plan anchored by river frontage.

Not addressed / residual: 1,000.9 m² merged restaurant footprint vs ~200 m² building: placement provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3/3/3.5/2 = 3.00, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.
