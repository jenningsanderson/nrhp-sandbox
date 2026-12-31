---
nrhp_ref: '72000193'
name: Sheldon Jackson School
state: alaska
county: Sitka
city: Sitka
address: Lincoln St.
gers_id: cdddb33d-89ec-4eb7-9c6f-c2390519922a
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -135.32257927999999
lat: 57.051181889999995
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000193.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000193.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000193
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.32257927999999
  lat: 57.051181889999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000843b61d354ea60c0c80e852a90864c40aba9769755ea60c0a0c959338d864c40e2cee04a51ea60c07fa9faf087864c4086c0368750ea60c0e9afa1e58a864c402a08799851ea60c04d897f338c864c40ad17433951ea60c0f351eba28d864c404df564fe51ea60c064d982948e864c4089f60c3c52ea60c0b2906fa58d864c40cae2fe2353ea60c03483f8c08e864c407612b64453ea60c06a824d428e864c40843b61d354ea60c0c80e852a90864c40
  bbox:
  - -135.3229482
  - 57.0510236
  - -135.3223301
  - 57.0512746
publishable: false
---

# 72000193 - Sheldon Jackson School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.5), footprintProblem `one-of-several`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'historic district includes seventeen contributing buildings'; core 'six Craftsmen-style two-story' buildings
- 'protruding roof brackets, projecting balconies and porches, recessed entries, and wood shingle siding'; 'steep pitch jerkinhead gable roof... louvered-triangular dormers'
- Photos: shingle-sided two-story Craftsman halls, steep roofs, dormers, multi-pane double-hung windows (Tillie Paul Manor view)

## Match decision

point in Whitmore Hall footprint (473m2); Sheldon Jackson is a 17-contributing-building district, Whitmore modeled, rest flagged
footprintProblem: `one-of-several` (judge-confirmed 2026-12-30).

## Stages

1. Massing: long two-story Whitmore block + projecting bay/porch wing, steep hip roof.
2. Openings: ten-bay long faces, recessed entry, porch columns.
3. Materials: dark wood shingles, pale trim, dormers, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.45, 0.36, 0.28, 1], roof [0.32, 0.3, 0.29, 1], accent [0.85, 0.83, 0.78, 1], texture shingle. Eave 6.8m, total 10.4m.

## Gaps

- One-of-several: only Whitmore Hall footprint modeled; other 16 contributing buildings not modeled; jerkinhead approximated as hip

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 3.0 / 3.0 / 2.5 / 3.0 / 2.5, mean 2.80, HELD, footprintProblem `one-of-several`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): remodelled at 114x31 ft with central recessed porch/entry (recess panel, timber columns, pediment gable, steps), north-centre enclosed bay above porch, triangular louvered dormers on east/west ends replacing gabled boxes, eave brackets, dark glazing (was pale accent); proud openings, panelized walls, wall baseColorFactor; one-of-several kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.0 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.5), footprintProblem `one-of-several`.
