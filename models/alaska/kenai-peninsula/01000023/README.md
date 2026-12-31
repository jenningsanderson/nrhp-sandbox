---
nrhp_ref: '01000023'
name: Thorn--Stingley House
state: alaska
county: Kenai Peninsula
city: Homer
address: 1660 E. End Rd.
gers_id: ca8f1412-00b7-4570-86ff-30dfe843a05b
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -151.50073327500002
lat: 59.656490149999996
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000023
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
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -151.50073327500002
  lat: 59.656490149999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000478bd8cc06f062c02b1ecd4708d44d40d6e99b8f06f062c0382ee3a606d44d40e355d63605f062c03e473f7507d44d406e47dd7305f062c03137291609d44d40478bd8cc06f062c02b1ecd4708d44d40
  bbox:
  - -151.5008301
  - 59.656453
  - -151.5006365
  - 59.6565273
publishable: false
---

# 01000023 - Thorn--Stingley House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- 3-story frame bungalow/cottage, steep gable, two front dormers, shed addition at west rear, horizontal shiplap upper walls over vertical-board basement
- 3-bay front, off-center door under decorative gable, band of three double-hung windows with shutters left, single window right, garage under SW corner
- Photos: pale siding, dark steep roof, front balcony/porch, tall exterior chimney on gable end

## Match decision

exact-name Thorn-Stingley House pool footprint 55m2/9.7x5.8m, 287m from legacy-offset NRHP point; name convergence strong, distance flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: steep-gable 3-story cottage on named footprint.
2. Openings: 3-bay front, band windows, off-center door.
3. Materials: pale shiplap, dark roof, two dormers, porch balcony, chimney.

## Palette / heights

Wall [0.86, 0.84, 0.78, 1], roof [0.3, 0.29, 0.28, 1], accent [0.22, 0.24, 0.26, 1], texture clapboard. Eave 6.6m, total 9.4m.

## Gaps

- 287m name match flagged unsure; footprint small for 3-story description, modeled vertically on footprint; garage door as dark panel

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.20 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.5), footprintProblem `unsure-match`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Front rebuilt to the documented 3-bay facade: band of three shuttered living-room windows left of the slightly off-centre door, single bedroom window right, decorative gable on posts over the door, paneled double garage doors (six panes each) under the SW corner on the west end, drip molding between horizontal/vertical shiplap.

Unaddressed / still open: Footprint identity unverified (exact-name outline 287 m from NRHP point, 55 m2, narrow for the house) — unsure-match kept; no aerial/Mapillary verification in cache, house not inflated to a different outline.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `unsure-match`.
