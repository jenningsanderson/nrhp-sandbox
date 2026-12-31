---
nrhp_ref: '98000567'
name: Loussac--Sogn Building
state: alaska
county: Anchorage
city: Anchorage
address: 425 D St.
gers_id: 299d2008-b964-45d3-bc49-8659fc0c8c2b
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -149.88888428
lat: 61.217825340000005
eave_height_m: 10.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000567
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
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
  lon: -149.88888428
  lat: 61.217825340000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000089c6246d74bc62c0e9ae3610dc9b4e40380884e76fbc62c042b28009dc9b4e40f64608ea6fbc62c081199d3de19b4e4067ba320370bc62c07e2fcf94e79b4e407184567174bc62c07e2fcf94e79b4e4089c6246d74bc62c0e9ae3610dc9b4e40
  bbox:
  - -149.8892142
  - 61.2176525
  - -149.8886602
  - 61.2180048
publishable: false
---

# 98000567 - Loussac--Sogn Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.0), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos viewed)

- About 100x140ft 3-story Art Moderne reinforced-concrete building, entrance on west D St short side, dark green ceramic tile base 3ft1in, shops on both street sides
- Angled store windows on 5th Ave, horizontal window bands with spandrels/string courses, narrow vertical-line panels
- Photos: pale 3-story Moderne block, horizontal window bands, corner storefronts, entrance tower with name panel

## Match decision

exact-name Loussac-Sogn Building pool footprint 1144m2/41.3x32.0m, h9.92 at 425 D St, 1131m from NRHP point; near-point Rowan Pacific Rim candidate is a different building and was rejected; flagged unsure-match for distance
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 3-story Moderne block on named footprint, entrance tower west.
2. Openings: horizontal window bands, ground shops.
3. Materials: pale concrete, dark green tile base, string courses.

## Palette / heights

Wall [0.84, 0.82, 0.77, 1], roof [0.48, 0.47, 0.45, 1], accent [0.16, 0.32, 0.27, 1], texture stucco. Eave 10.0m, total 11.6m.

## Gaps

- 1131m name match flagged unsure; angled store windows squared; name panel unlettered

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.20 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.5/3.0), footprintProblem `unsure-match`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Shopfronts with stepped awnings on both street sides (long side glazed, awnings both sides); angled triangular store-window bays at both front corners; spandrel panels between upper windows strengthened; entrance tower given vertical fins and canopy.

Unaddressed / still open: Exact-name footprint 1131 m from NRHP point — unsure-match kept despite address convergence; address verification not recorded in cache.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.0), footprintProblem `unsure-match`.
