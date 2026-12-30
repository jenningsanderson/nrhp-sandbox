---
nrhp_ref: '87001282'
name: Russian-American Building No. 29
state: alaska
county: Sitka
city: Sitka
address: 202--204 Lincoln St.
gers_id: 72c2da09-8efd-4948-ba07-0a928875c47b
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -135.33651715
lat: 57.0495901
eave_height_m: 6.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001282
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.33651715
  lat: 57.0495901
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d09f9163c6ea60c043cfc18e5a864c40f4eed984c5ea60c022dd747055864c40f3d2a81bc3ea60c050e50f6157864c40ce8360fac3ea60c071d75c7f5c864c40d09f9163c6ea60c043cfc18e5a864c40
  bbox:
  - -135.3367174
  - 57.0494824
  - -135.3363169
  - 57.0496978
publishable: false
---

# 87001282 - Russian-American Building No. 29

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'massive log buildings with steeply pitched roofs'; 'two-story building, stone foundation and tile roof'
- 'logs painted a dull yellow, metal roofs were red'; hewn-log officers residence/warehouse
- Photos: historic waterfront views, steep-roofed log block near cathedral

## Match decision

named Building No.29 point-in-footprint 353m2
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story hewn-log block on stone foundation, steep gable.
2. Openings: seven-bay fronts, central entry.
3. Materials: dull-yellow logs, red metal/tile roof, chimneys.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.76, 0.66, 0.42, 1], roof [0.58, 0.28, 0.2, 1], accent [0.18, 0.16, 0.14, 1], texture log. Eave 6.6m, total 10.8m.

## Gaps

- Historic yellow/red palette from text; current siding may differ

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.0 / 3.0 / 2.5 / 3.5 / 2.5, mean 2.90, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): modelled inside outline at documented six-bay facade with four front dormers, front gallery on posts with shed roof, central portico, visible gallery/addition joint (vertical break, lower east eave line), hewn-log course banding, stone foundation; proud openings, panelized walls, wall baseColorFactor; too-big kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/2.5), footprintProblem `too-big`.
