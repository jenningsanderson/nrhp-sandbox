---
nrhp_ref: '87000652'
name: Seward Depot
state: alaska
county: Kenai Peninsula
city: Seward
address: 501 Railway Ave.
gers_id: bab17ccb-79db-4c47-a5bc-7b56312fff9e
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.43879477500002
lat: 60.100720175
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000652.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000652.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000652
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.43879477500002
  lat: 60.100720175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b1f3db7c08ae62c04e637b2de80c4e4032c04f660dae62c02ccd5257e30c4e405346b7b90cae62c00ae93a9ee00c4e40b82979d007ae62c0c03e3a75e50c4e40b1f3db7c08ae62c04e637b2de80c4e40
  bbox:
  - -149.4391357
  - 60.1006048
  - -149.4384539
  - 60.1008355
publishable: false
---

# 87000652 - Seward Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Craftsman railroad depot with freight/baggage and office areas, dormer windows in three banks of three lights, freight doors, shiplap siding, asphalt shingles, painted blue exterior in nomination era
- Photos: long low depot, broad hip/gable roof with deep eaves, platform canopy, regular windows and freight doors, SEWARD sign on roof

## Match decision

exact-name Seward Depot pool footprint 380m2/37.1x10.3m, 786m from NRHP point; boundary about 100x30ft, footprint too-big, depot modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: long low depot block inside named footprint, broad hip roof.
2. Openings: regular windows, freight doors, three dormer banks.
3. Materials: blue shiplap, dark shingles, platform canopy, sign board.

## Palette / heights

Wall [0.3, 0.42, 0.55, 1], roof [0.3, 0.29, 0.28, 1], accent [0.88, 0.86, 0.8, 1], texture clapboard. Eave 4.4m, total 7.0m.

## Gaps

- Footprint too-big vs boundary; sign lettering not modeled; blue paint from nomination era

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.30 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

SEWARD sign board seated into the roof slope with raised SEWARD lettering; freight doors strengthened front and rear (frames, rails, centre stile, diagonal braces).

Unaddressed / still open: Footprint too-big (380 m2 vs ~100x30 ft depot) — documented length kept; outline not rechecked in latest Overture this round.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `too-big`.
