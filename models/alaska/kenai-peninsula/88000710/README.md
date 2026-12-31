---
nrhp_ref: '88000710'
name: Brown & Hawkins Store
state: alaska
county: Kenai Peninsula
city: Seward
address: 205, 207, 209 Fourth Ave.
gers_id: fe5ada85-398f-42e0-a6e4-07652ada37f0
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -149.44095330000002
lat: 60.101409616666665
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000710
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
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.44095330000002
  lat: 60.101409616666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d3437e471eae62c08878358af60c4e407cf6b75f19ae62c04cbca882f60c4e404348275c19ae62c02ae109bdfe0c4e40b89a2b391dae62c0d1ddbfc3fe0c4e40fd69a33a1dae62c079e6e5b0fb0c4e40df6465451eae62c0a36593b2fb0c4e40d3437e471eae62c08878358af60c4e40
  bbox:
  - -149.4411962
  - 60.1012729
  - -149.4405957
  - 60.1015248
publishable: false
---

# 88000710 - Brown & Hawkins Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- Evolved store: 2-story frame, single false-front facade across buildings, balcony on eight slim columns (1909), paired 1/1 upper windows
- Tall false front with entablature/cornice, ground storefronts, 1-story hardware wing to south
- Photos: long false-front storefront with BROWN & HAWKINS sign, balcony/awning, display windows

## Match decision

exact-name Brown & Hawkins Store pool footprint 849m2/35.0x29.4m, 85m from NRHP point; three contributing buildings merged in one polygon, documented false-front store modeled inside
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30; merged footprint).

## Stages

1. Massing: 2-story store + hardware wing + rear block inside merged footprint.
2. Openings: paired upper windows, storefronts, center door.
3. Materials: pale frame siding, tall false front with sign board/cornice, columned balcony.

## Palette / heights

Wall [0.84, 0.8, 0.72, 1], roof [0.42, 0.4, 0.38, 1], accent [0.18, 0.2, 0.22, 1], texture clapboard. Eave 6.6m, total 9.2m.

## Gaps

- Merged footprint: rear block and hardware wing simplified; sign lettering not modeled; balcony shown as awning slab on eight columns

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.80 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.0/2.0), footprintProblem `one-of-several`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Three contributing buildings represented distinctly behind the unified false front (hardware dept left 1-storey+attic, deep 1904 store centre, 1907 building right), each with its own gable roof behind the false front (was flat-roofed blocks), seam strips, rear freight doors, side windows; awning slab converted to railed second-floor balcony on the eight columns; full entablature with dentil row and cornice; BROWN & HAWKINS lettering on the sign board.

Unaddressed / still open: Merged 849 m2 footprint (three buildings in one polygon) still one-of-several; building depths approximate within the polygon.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `one-of-several`.
