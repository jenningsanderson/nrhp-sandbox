---
nrhp_ref: '78000527'
name: Alaska Steam Laundry
state: alaska
county: Juneau
city: Juneau
address: 174 S. Franklin St.
gers_id: 4905cf44-c33d-4ab3-9f01-5ae93b2b6d7e
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -134.40528554
lat: 58.299916640000006
eave_height_m: 9.8
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000527.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000527.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000527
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
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.40528554
  lat: 58.299916640000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d90f0c7bf5cc60c0aed0ac1166264d40c939b187f6cc60c095264ae768264d40b0a3bb35facc60c0f1b73d4162264d4021d56652f9cc60c0107bfc3960264d4039a407f4f8cc60c081a66fe360264d40d90f0c7bf5cc60c0aed0ac1166264d40
  bbox:
  - -134.4055432
  - 58.2998116
  - -134.4049659
  - 58.3000764
publishable: false
---

# 78000527 - Alaska Steam Laundry

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- "commanding semi-circular tower which juts from the left-hand corner second story, with conical roof a story higher"
- "Front dimensions of the building are 39 feet... measures 32 feet high along the roof line, with the tower roof rising 8 feet above this. Length of the building is 60 feet"
- "Twenty-four scrolled beams overhang the lower roof at tower and front elevation... parquet shingle pattern"
- Photo p.1: tower with conical roof at left corner, plate-glass storefront, shiplap upper floor.

## Match decision

Chosen 4905cf44 nearest at 0.3m; width 12.1m matches documented 39ft front, but 34.5m length vs documented 60ft (18.3m) shows merged depth, footprintProblem=too-big. Documented length modelled at front end; merged remainder excluded.
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-story block, front roof slope, semi-circular tower + conical roof.
2. Openings: plate-glass storefront, large upper windows, tower windows, side/back windows.
3. Materials/refinement: scrolled-beam brackets, storefront cornice, flagpole, base, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Shiplap warm gray-brown, dark parquet shingle roof. Eave 9.8m, tower top 14.8m with flagpole.

## Gaps

- Merged footprint too-big; rear extent approximate.
- Tower window placement approximated on cylinder.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.0 / 2.5 / 3.5 / 3.5 / 2.5, mean 3.00, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): semi-circular tower now juts from the second story only (corbelled base at storefront-cornice level, brackets under the jut; was a full-height hanging cylinder), steep conical roof top 12.25 m = 8 ft above the 32 ft roof line, 6 ft flagpole to 14.2 m; documented counts - 17 windows on each side (9 upper + 8 lower), 12 rear, nine large upper front windows including 3 tower windows; front parquet-shingle roof slope with shingle courses + side/rear parapets (not a broad shed); 24 scrolled beams; openings proud, panelized walls, wall baseColorFactor. Documented 39x60 ft inside merged footprint.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `too-big`.
