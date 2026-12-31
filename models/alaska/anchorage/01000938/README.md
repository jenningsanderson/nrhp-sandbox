---
nrhp_ref: 01000938
name: Spring Creek Lodge
state: alaska
county: Anchorage
city: Chugiak
address: 18939 Old Glen Hwy.
gers_id: 9ca2c640-5f6a-4170-a110-cadec99c2f8e
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -149.46732500000002
lat: 61.3911885
eave_height_m: 3.5
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000938
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.46732500000002
  lat: 61.3911885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000239f573cf5ae62c04ab6ba9c12b24e405aa148f7f3ae62c05798bed710b24e407847c66af3ae62c0f75b3b5112b24e404145d5aff4ae62c0ea79371614b24e40239f573cf5ae62c04ab6ba9c12b24e40
  bbox:
  - -149.467436
  - 61.391139
  - -149.467214
  - 61.391238
publishable: false
---

# 01000938 - Spring Creek Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.0/3.0/3.5/4.0/2.5), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos viewed)

- T-plan peeled-log lodge: main block 20x36ft plus rear kitchen 10x24ft cross-gable, split-log gable siding, asphalt shingles, sheet-metal chimneys
- Photos: dark log lodge, broad gable roof, multi-pane windows, side/rear wing

## Match decision

candidate 3 (63m2/10.2x6.1m) at 26.9m equals documented main lodge 36x20ft; smaller fragments rejected; rear kitchen addition exceeds footprint, flagged too-small
footprintProblem: `too-small` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main log block + cross-gable kitchen wing on footprint.
2. Openings: multi-pane windows, front door under porch roof.
3. Materials: peeled logs, asphalt shingles, sheet-metal chimneys.

## Palette / heights

Wall [0.4, 0.31, 0.22, 1], roof [0.32, 0.3, 0.28, 1], accent [0.85, 0.82, 0.74, 1], texture log. Eave 3.5m, total 5.6m.

## Gaps

- Footprint too-small for full T-plan; kitchen wing compressed into footprint east end

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.00 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.5), footprintProblem `too-small`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Unverified front porch columns/slab removed; protruding log corner ends (~1 ft past corners) on main and kitchen sections; split-log vertical siding strips on gable ends; concrete foundation bands.

Unaddressed / still open: Footprint too-small (63 m2) for documented 20x36 ft + 10x24 ft T-plan — proportions remain compressed, too-small kept; no larger/T outline found in cache.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.0/3.0/3.5/4.0/2.5), footprintProblem `too-small`.
