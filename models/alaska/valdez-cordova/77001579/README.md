---
nrhp_ref: '77001579'
name: Gakona Roadhouse
state: alaska
county: Valdez-Cordova
city: Gakona
address: Mile 205, Glenn Hwy.
gers_id: 9564660b-6dec-46b3-8139-a4cc64b7a3f4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -145.30312136666666
lat: 62.30233274166667
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001579.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001579.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001579
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-e sculptor
  judge_agent: a944f5f9-991c-45f9-b1de-d98dd2cf608c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -145.30312136666666
  lat: 62.30233274166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d92c4d00b42962c00ff857eab4264f4011798148b52962c002d4d4b2b5264f401a2dacc0b52962c0aa66310cb3264f40e2e07778b42962c0b78ab443b2264f40dcdb8882b42962c02ea7a90ab2264f402210f978b22962c04046e5cbb0264f4051c2a794b22962c08854072fb0264f40e7fae362b12962c0e271f673af264f40e7429bd2b02962c0691b7fa2b2264f4073d5e18db12962c010a26b15b3264f40fc2eb65ab12962c00f12fd35b4264f40952fc3dab32962c0918ebcbdb5264f40d92c4d00b42962c00ff857eab4264f40
  bbox:
  - -145.3034366
  - 62.3022294
  - -145.3028348
  - 62.3024213
publishable: false
---

# 77001579 - Gakona Roadhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'two-story rectangular log structure... original 20 X 30 feet, one-story 15 X 30 lean-to east; corrugated metal medium-gabled roof'
- 'doorway center of 20-foot side bordered by three 9-pane windows, one above door'; saddle-corner horizontal logs
- Photo: two-story log gable front, central door, 9-pane windows, metal roof

## Match decision

point-in-footprint Gakona Lodge complex 364m2 vs documented roadhouse ~98m2; documented log roadhouse modeled inside footprint
footprintProblem: `too-big` (provisional, sculptor assessment).

## Stages

1. Massing: two-story log block + one-story east lean-to, gable roof.
2. Openings: three 9-pane windows around/above central door, side windows.
3. Materials: horizontal logs, corrugated metal roof, chimney.

5. Judge fix (stage 5): openings cut to documented front pattern (centre door on 20-ft gable end, two flanking + one above-door 9-pane windows with head below eave, no door overlap) plus lean-to 2x3 ft south window, three east windows and north door only; all invented side/rear windows removed, documented 20x30 ft block + 15x30 ft lean-to kept; too-big complex footprint flag kept. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Wall [0.42, 0.32, 0.22, 1], roof [0.55, 0.56, 0.55, 1], accent [0.85, 0.82, 0.74, 1], texture log. Eave 5.6m, total 7.8m.

## Gaps

- Footprint too-big (lodge complex merged); later larger lodge/outbuildings not modeled

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.90. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`.
