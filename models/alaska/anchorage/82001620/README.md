---
nrhp_ref: '82001620'
name: Fourth Avenue Theatre (AHRS Site No. ANC-284)
state: alaska
county: Anchorage
city: Anchorage
address: 630 W. 4th Ave.
gers_id: b5bf6c3d-5195-4e3a-98e3-f67a10fa52f8
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -149.89586062
lat: 61.21831264
eave_height_m: 12.4
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001620
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.89586062
  lat: 61.21831264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000e59d4319aabc62c0d6011077f59b4e401c2cf75dacbc62c08203b573f59b4e40690e5a59acbc62c0f83e0bf8eb9b4e40d6123ccfa9bc62c075bc13fdeb9b4e40a380a3d3a9bc62c06bc1e677f59b4e40e59d4319aabc62c0d6011077f59b4e40
  bbox:
  - -149.8960409
  - 61.2181387
  - -149.8957287
  - 61.2184286
publishable: false
---

# 82001620 - Fourth Avenue Theatre (AHRS Site No. ANC-284)

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.0/2.0), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos viewed)

- Lathrop Building 86ft9in x 150ft, theatre 61ft8in wide x 130ft deep, Art Deco, 4-story pylon with vertical lettering, marquee, travertine ground floor
- Photos: streamlined theatre block, tall vertical 4TH AVENUE sign pylon, marquee, stepped massing

## Match decision

candidate 0 (537m2/33.4x19.4m) at 17.4m chosen, Trapper Jack candidate rejected; documented Lathrop Building/theatre larger than footprint, flagged too-small
footprintProblem: `too-small` (judge-confirmed 2026-12-30).

## Stages

1. Massing: theatre block + sign pylon inside footprint.
2. Openings: upper windows, ground entrance under marquee.
3. Materials: pale Art Deco stucco/travertine base, red sign slab and marquee.

## Palette / heights

Wall [0.82, 0.78, 0.7, 1], roof [0.44, 0.42, 0.4, 1], accent [0.55, 0.16, 0.14, 1], texture stucco. Eave 12.4m, total 17.2m.

## Gaps

- Footprint too-small vs documented theatre; vertical lettering as red sign slab without letters; orientation per footprint

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.70 (massing/openings/features/materials/footprint 3.0/2.5/3.0/3.0/2.0), footprintProblem `too-small`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Facade fenestration regularised into Deco bays: dark-glass windows (was small red irregular) in even rhythm on all elevations with vertical piers between bays; stepped/streamlined parapet on both long sides; marquee enlarged on four columns with fascia and bulb row.

Unaddressed / still open: Footprint too-small (537 m2 vs Lathrop 86x150 ft / theatre 62x130 ft) kept labelled; sign lettering not added (theatre name not in cached excerpt — not invented).

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.0/2.0), footprintProblem `too-small`.
