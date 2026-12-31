---
nrhp_ref: '78000526'
name: Alaskan Hotel
state: alaska
county: Juneau
city: Juneau
address: 167 S. Franklin St.
gers_id: e8fbc61e-ff5e-409b-83c4-e1e482f262d5
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -134.40471997272726
lat: 58.30038431818182
eave_height_m: 10.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000526.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000526.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000526
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.40471997272726
  lat: 58.30038431818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000001ba6118ef4cc60c0d0d1aa9674264d4046cec29ef6cc60c013cda89e71264d40f73fc05af5cc60c0e6400fb56d264d4051a80249f3cc60c0a34511ad70264d40d7f6764bf2cc60c0f50f221972264d409002fa33f2cc60c0f5b3fdd071264d40e490c316f1cc60c0ade75a6a73264d402bdec83cf2cc60c0942353f476264d40bfdf1e3af3cc60c0d618198975264d4087037c12f3cc60c0f4d59f0e75264d40fdd41d30f4cc60c03ca2427573264d401ba6118ef4cc60c0d0d1aa9674264d40
  bbox:
  - -134.405105
  - 58.300223
  - -134.4044298
  - 58.3005052
publishable: false
---

# 78000526 - Alaskan Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.5/2.5), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- "free standing frame, three story structure... On the front, it has a coating of stucco; the sides and back are covered with wood planking and some sheet metal"
- "two massive bay windows extending from the roof eves to the overhang of the two main front entrances. This grouping of 16 front windows"
- "dimensions: Main 48x70, 2nd 48x90, 3rd 48x90" ft; flat tar roof; wooden awning.
- Photo p.1: bay-window front, ALASKAN sign, awning, stucco facade.

## Match decision

NRHP point (-134.2969,58.2980) is ~6.5km east of 167 S. Franklin St, so matches.json has zero candidates. Chosen e8fbc61e "Alaskan Hotel & Bar" from the same-release Overture pool at the documented address area (520m2, main block 27.4m = 90ft); footprintProblem=wrong-shape (annex included).
footprintProblem: `wrong-shape` (judge-confirmed 2026-12-30).

## Stages

1. Massing: main three-story block + annex, flat roofs.
2. Openings: two bay windows with 16 grouped windows, plate glass, entry, back/end/annex windows.
3. Materials/refinement: bay mini-roofs+brackets, awning, sign band, foundation, roof vent.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Stucco tan front, dark flat roof, dark glazing. Eave 10.2m, parapet 11.0m.

## Gaps

- Match recovered by name from pool, not matcher top-5; judge should verify identity.
- Annex undocumented in nomination; sign lettering as band only.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.0 / 3.0 / 2.5 / 3.0 / 2.5, mean 2.80, HELD, footprintProblem `wrong-shape`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): two massive bay windows now genuinely projecting trapezoidal bays jutting 1.7 m from eaves to entrance overhang, angled side lights, bay caps/sills/brackets - 4 windows per bay per floor = documented grouping of 16; stucco front vs wood/sheet-metal sides/back differentiated (wall vs trim material); undocumented annex lowered to subordinate height; second main entrance, denser side/back windows; openings proud, panelized walls, wall baseColorFactor. Identity by name+address+90 ft dimension; NRHP point erroneous, never used.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.0/3.5/3.5/3.5/2.5), footprintProblem `wrong-shape`.
