---
nrhp_ref: 08000882
name: McKinley Tower Apartments
state: alaska
county: Anchorage
city: Anchorage
address: 337 E. 4th Ave.
gers_id: 20db38ca-63a6-474f-afa0-5f9ba1396885
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -149.88232141
lat: 61.21728261
eave_height_m: 37.2
total_height_m: 38.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000882.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000882.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000882
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.88232141
  lat: 61.21728261
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005be1a7bb3cbc62c017388f79d39b4e40083bc5aa41bc62c02f7a5d75d39b4e40debb17a941bc62c0eb75e679cb9b4e408c8521723abc62c092729c80cb9b4e40a7d5eb713abc62c0b0d3febdca9b4e40fe49d7a737bc62c06f1283c0ca9b4e400d79baa937bc62c01d0f6c4bd39b4e40b83d41623bbc62c05ed0e748d39b4e40b83d41623bbc62c0b2e8e797d29b4e40763172bb3cbc62c088693a96d29b4e405be1a7bb3cbc62c017388f79d39b4e40
  bbox:
  - -149.883016
  - 61.2171247
  - -149.8817939
  - 61.2173912
publishable: false
---

# 08000882 - McKinley Tower Apartments

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.0/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7 read; Photos PDF is a placeholder, form from Section 7)

- 14-story International Style concrete tower 130x52ft, 122ft tall, off-white/green, glass-to-glass corners, corner-only fenestration on north/south, rusticated first story
- Photos placeholder; form from Section 7 description

## Match decision

point-in candidate 1785m2/68.9x35.1m merged with adjacent low buildings; documented 130x52ft 14-story tower modeled inside, flagged merged
footprintProblem: `too-big` (judge-confirmed 2026-12-30; merged footprint).

## Stages

1. Massing: documented 14-story tower inside merged footprint + low annexes.
2. Openings: corner fenestration bands, ground entrance.
3. Materials: off-white concrete, green glass corners, rusticated base.

## Palette / heights

Wall [0.84, 0.85, 0.8, 1], roof [0.45, 0.47, 0.45, 1], accent [0.22, 0.34, 0.3, 1], texture stucco. Eave 37.2m, total 38.2m.

## Gaps

- Merged footprint: low annex blocks approximate adjacent buildings in polygon; window rhythm every fourth floor (renderer tractability); glass corners as green strips

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.50 (massing/openings/features/materials/footprint 3.0/2.0/2.5/3.0/2.0), footprintProblem `too-big`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Windows modelled on every one of the 14 floors in regular bays (simple proud panels: 8 bays long sides, 3 short sides); full-height glass-to-glass corner strips on all four corners; low annex blocks (adjacent buildings) removed; entrance canopy added.

Unaddressed / still open: Photos placeholder (correspondence only) — judged from Section 7 text; footprint too-big/merged (1785 m2 vs 130x52 ft tower), tower-only outline not rechecked this round.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.0/2.0), footprintProblem `too-big`.
