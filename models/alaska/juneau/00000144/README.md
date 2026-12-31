---
nrhp_ref: '00000144'
name: MacKinnon Apartments
state: alaska
county: Juneau
city: Juneau
address: 236 Third St.
gers_id: 2a11e266-eb24-4c74-aa7b-24ee42502b92
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -134.40617325
lat: 58.30263975
eave_height_m: 9.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000144
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.40617325
  lat: 58.30263975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089a18b3cffcc60c0e9e1ba18b9264d405e031198fdcc60c046de8321bc264d401baf8a81ffcc60c050d6b9b3c0264d40474d052601cd60c0f2d9f0aabd264d4089a18b3cffcc60c0e9e1ba18b9264d40
  bbox:
  - -134.4063902
  - 58.3025237
  - -134.4059563
  - 58.3027558
publishable: false
---

# 00000144 - MacKinnon Apartments

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-small`.

## Evidence (nomination Section 7, read; Photos viewed)

- "rectangular, three story, wood frame apartment building is covered with stucco... originally measured 50 by 80 feet. In 1959, an addition on the rear... 50 by 100 feet"
- "dentals along the cornice that extends around the building, and quoins at the corners. The roof is flat"
- "right elevation parallels Franklin Street. It has seven bays"
- Photos pp.1-2: stucco block at Franklin/Third, paired windows, quoins, flat roof.

## Match decision

Two candidates at 9.5m (235m2 L-shape, h5.4) and 10.4m (324m2 rectangle 20.8x15.8m, h7.78). Chosen 2a11e266: width 15.8m = documented 50ft, rectangular plan and taller height fit the 3-story block; L-shape rejected as neighboring fragment. Footprint shorter than documented 100ft length, footprintProblem=too-small, identity assumptive.
footprintProblem: `too-small` (judge-confirmed 2026-12-30).

## Stages

1. Massing: three-story rectangular block, flat parapet roof.
2. Openings: central entry+side lights, paired 6/1 front, seven-bay Franklin side, rear/end windows.
3. Materials/refinement: dentil cornice, corner quoins, entry hood+brackets, steps, base band.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Warm stucco, dark flat roof, dark glazing, pale trim. Eave 9.6m, parapet 10.3m.

## Gaps

- Footprint too-small (1959 rear addition not in footprint); identity assumptive between two candidates.
- Stucco color from B/W photos (mid-tone) only.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.5 / 3.0 / 3.0 / 3.5 / 2.5, mean 3.10, HELD, footprintProblem `too-small`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): corner quoins rescaled to shallow alternating stucco blocks (0.08 m proud, long/short courses; was log-cabin notching); Franklin St seven bays now the documented paired / two-single / paired / paired / single / paired / triple sequence on all three floors; dentil row added under the cornice; openings proud boxes, panelized walls, wall baseColorFactor. Documented 50x100 ft plan still exceeds the 20.8x15.8 m footprint (too-small, identity assumptive) - not stretched beyond the ring.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.5), footprintProblem `too-small`.
