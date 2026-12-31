---
nrhp_ref: '85001275'
name: Valentine Building
state: alaska
county: Juneau
city: Juneau
address: 202 Front St.
gers_id: e899a2c7-341f-4ed0-8973-8aa2b14fdf2b
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -134.406007925
lat: 58.3006666
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001275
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
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.406007925
  lat: 58.3006666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b52ca924fccc60c04aad9c627a264d40d63b37c8ffcc60c06aef9de282264d404ba654d3ffcc60c02ddca8047a264d4085d61e51fccc60c0e08618af79264d40b52ca924fccc60c04aad9c627a264d40
  bbox:
  - -134.4062287
  - 58.3005885
  - -134.4057792
  - 58.3008693
publishable: false
---

# 85001275 - Valentine Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.0), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- "ornate, irregular, two story, wooden frame, commercial structure... five bays totaling one hundred feet long on the Seward street facade... four bays totaling fifty-one and one half feet long on the Front street facade"
- "vertical shiplap siding, with multiple varieties of applied wooden ornamentation... fluted pilasters, elaborate carved corbels, swags... two differently scaled runs of dentils, and a Victorian, pronounced cornice"
- Photo p.1: corner view — two-story ornate block, storefronts, regular upper sash, cornice.

## Match decision

Point-in candidate ab98e38e is a 48m2 fragment (rejected: too-small for 100x51.5ft building). Chosen e899a2c7 at 20.4m, 423m2 vs documented ~480m2, footprintProblem=wrong-shape (irregular quad).
footprintProblem: `wrong-shape` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story block, flat parapet roof.
2. Openings: five Seward storefront bays+transoms, upper sash triples, Front St bays, rear windows.
3. Materials/refinement: cornice+corbels, pilasters, awnings, base band, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Painted shiplap cream-tan, dark flat roof, pale ornament trim. Eave 8.2m, parapet 9.0m.

## Gaps

- Footprint wrong-shape; irregular plan simplified to rectangle.
- Applied ornament (swags/capitals) approximated by pilasters/brackets.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.5 / 3.5 / 3.0 / 3.5 / 3.0, mean 3.30, HELD, footprintProblem `wrong-shape`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): applied ornament at legible scale: pronounced cornice, two differently scaled dentil runs, fluted pilasters with capitals/bases on Seward and Front St facades, swag garlands sagging between pilasters on both facades; openings proud, panelized walls, wall baseColorFactor. Irregular five-sided plan still regularised to the footprint rectangle (wrong-shape).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/3.0), footprintProblem `wrong-shape`.
