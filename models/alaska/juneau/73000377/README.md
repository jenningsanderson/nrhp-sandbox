---
nrhp_ref: '73000377'
name: St. Nicholas Russian Orthodox Church
state: alaska
county: Juneau
city: Juneau
address: 326 5th St.
gers_id: 9a2ff207-6733-46a6-86b8-7686b9f44972
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -134.40898243636363
lat: 58.30315077272728
eave_height_m: 3.9
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000377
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
  lon: -134.40898243636363
  lat: 58.30315077272728
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000c16f438c17cd60c091aee309ce264d4044c4286317cd60c079fc83edcc264d406ea296e616cd60c0f7c14362cc264d40d425885f16cd60c0d9d6aab8cc264d4001570d1d16cd60c03d5464becd264d40c8f0338915cd60c0035c902dcb264d403406e79d14cd60c038279b17cc264d40b48e4f6d15cd60c02b9b83b1cf264d407e02284616cd60c0c046edd9ce264d405424bac216cd60c0d7400466cf264d40eea0c84917cd60c0f52b9d0fcf264d40c16f438c17cd60c091aee309ce264d40
  bbox:
  - -134.4091245
  - 58.3030755
  - -134.4087667
  - 58.3032133
publishable: false
---

# 73000377 - St. Nicholas Russian Orthodox Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- "small wood frame structure built on an octagonal plan with a small covered entryway extending from one of its eight sides"
- "Seven of the eight sides have large eight-light windows... small cupolas on four of the eight panels... onion dome capped by an Orthodox cross"
- "A smaller cross tops the belfry that is on the covered entryway"
- Photo p.1: white octagon, faceted shingle roof, onion dome, entry belfry left.

## Match decision

Nearest candidates are the Bergmann Hotel footprint and a 355m2 rectangle (rejected). Chosen 9a2ff207 by name "St. Nicholas Orthodox Church" (name-sim 0.87, edge 29.6m); ring shows octagon + hall extension, footprintProblem=wrong-shape.
footprintProblem: `wrong-shape` (judge-confirmed 2026-12-30).

## Stages

1. Massing: octagonal prism, faceted cone roof, drum+onion dome, entry, hall extension.
2. Openings: eight-light window on seven octagon sides, entry/hall doors and windows.
3. Materials/refinement: four roof cupolas, Orthodox cross, belfry+cross, steps.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

White siding, blue-gray shingle roof/dome. Eave 3.9m, cross top 9.6m.

## Gaps

- Onion profile approximated with cone; hall extension undocumented in nomination.
- Footprint wrong-shape; octagon position within it approximate.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.5 / 3.5 / 3.0 / 3.5 / 2.5, mean 3.20, HELD, footprintProblem `wrong-shape`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): onion dome rebuilt with a true lathe profile (swelling bulb low, tapering point; was a plain cone) on its drum, Orthodox cross above; open entry belfry (four corner posts, entablature, pyramidal spire, smaller cross; was a spirelet); hall extension lowered/narrowed to subordinate mass inside the wrong-shape complex footprint; eight-light window subdivision added; openings proud, panelized walls, wall baseColorFactor.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/4.0/3.5/2.5), footprintProblem `wrong-shape`.
