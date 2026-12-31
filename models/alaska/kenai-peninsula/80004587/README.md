---
nrhp_ref: '80004587'
name: Sts. Sergius and Herman of Valaam Church
state: alaska
county: Kenai Peninsula
city: English Bay
address: In English Bay
gers_id: 909afbca-bddb-4aa8-9c23-bf5f115bff54
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -151.9215999625
lat: 59.3564297
eave_height_m: 4.3
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004587
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -151.9215999625
  lat: 59.3564297
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005bb395977cfd62c0aa543f259dad4d4038afa01f7cfd62c0256ab3fb9fad4d400445e2d47dfd62c0b4942c27a1ad4d40e9222af97dfd62c0ccc28d4aa0ad4d4078503f5e7efd62c00de02d90a0ad4d40d4a6a0917efd62c05b3bf6589fad4d40720635327efd62c002dc87179fad4d406f264b527efd62c0203dea549ead4d405bb395977cfd62c0aa543f259dad4d40
  bbox:
  - -151.9217003
  - 59.3563582
  - -151.9214018
  - 59.3564805
publishable: false
---

# 80004587 - Sts. Sergius and Herman of Valaam Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. Rendered with `pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.4 (massing/openings/features/materials/footprint 2.5/2.5/2.5/2.5/2.0), footprintProblem `unsure-match`.

## Evidence (fetched nomination excerpt is a different component - see evidence/gaps)

- Nomination Text/Photos PDFs fetched for this ref excerpt the Spruce Island chapel (KOD-196), not English Bay; not quoted as this building
- Footprint shape: main block with narrower west vestibule; Orthodox church typology: gable roof, cupola/onion dome with cross
- Mapillary panorama search at site returned no coverage (2026-12-30)

## Match decision

nearest candidate 140m2/15.6x10.4m at 6.5m, main block + narrower west vestibule shape consistent with Orthodox church; identity assumptive and nomination PDFs excerpt a different component, flagged unsure-match
footprintProblem: `unsure-match` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main church block + west vestibule on footprint.
2. Openings: three windows long walls, west door.
3. Materials: white siding assumed, dark gable roof, onion cupola with Orthodox cross.

## Palette / heights

Wall [0.88, 0.87, 0.82, 1], roof [0.34, 0.35, 0.36, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard. Eave 4.3m, total 10.2m.

## Gaps

- Evidence gap: nomination excerpt mismatch, no Mapillary coverage; form from footprint shape + Orthodox typology only, colors assumed white/dark; judge should verify against English Bay sources

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 2.40 (massing/openings/features/materials/footprint 2.5/2.5/2.5/2.5/2.0), footprintProblem `unsure-match`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Evidence-capped: no appearance invented. Unverified pointed-arch openings replaced with plain tall rectangles; massing/cupola remain labelled typology only.

Unaddressed / still open: Largest discrepancy unaddressed for lack of evidence: cached excerpt is the Spruce Island chapel, not this English Bay church; Mapillary no coverage; footprint assumptive (unsure-match). Needs English Bay-specific nomination pages/photos before any re-sculpt.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.4 (massing/openings/features/materials/footprint 2.5/2.5/2.5/2.5/2.0), footprintProblem `unsure-match`.
