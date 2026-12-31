---
nrhp_ref: '100003109'
name: Greater Friendship Baptist Church
state: alaska
county: Anchorage
city: Anchorage
address: 903 E 13th Ave.
gers_id: 0e6d59fb-f80c-4b70-a764-3d897d742a62
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.86641559999998
lat: 61.2098842
eave_height_m: 5.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003109
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.86641559999998
  lat: 61.2098842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bf65a950b8bb62c034c40ce8e09a4e4062d5c512bbbb62c0e6caa0dae09a4e40e249c109bbbb62c0432e8210da9a4e403fdaa447b8bb62c09027ee1dda9a4e40bf65a950b8bb62c034c40ce8e09a4e40
  bbox:
  - -149.8665861
  - 61.2097798
  - -149.8662451
  - 61.2099886
publishable: false
---

# 100003109 - Greater Friendship Baptist Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7 read; Photos PDF is a placeholder, form from Section 7)

- 1-story over raised basement concrete-block church, gable asphalt roof, small belfry and spire at south roof end, six bays with buttresses east/west
- Three sets of tall paired yellow-glass casements, arctic entries on east with grey lap siding and false fronts, south facade cross and inscribed slab, no south windows
- Photos placeholder; form from Section 7 description

## Match decision

point-in named Greater Friendship Baptist Church footprint 418m2/22.9x18.1m vs documented 40.2x75ft (280m2): footprint too-big, documented church modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented church block inside named footprint, gable roof.
2. Openings: tall paired casements between buttresses, arctic entries.
3. Materials: pale concrete block, dark asphalt roof, belfry spire with cross, facade cross.

## Palette / heights

Wall [0.8, 0.78, 0.72, 1], roof [0.32, 0.31, 0.3, 1], accent [0.85, 0.7, 0.3, 1], texture stucco. Eave 5.4m, total 12.2m.

## Gaps

- Footprint too-big; yellow glass as accent color; inscribed slab not lettered; arctic entries simplified

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.10 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.0/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Raised basement storey expressed (concrete band, regular basement windows, entry steps); inscribed slab (unlettered, with inscription lines) on the south facade; arctic entries rebuilt as grey lap-sided false fronts with slanted tops, gables behind and paired doors.

Unaddressed / still open: Photos placeholder — text-only evidence; footprint too-big (418 m2 named vs documented 280 m2), documented size kept.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.0/2.5), footprintProblem `too-big`.
