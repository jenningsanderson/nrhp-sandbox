---
nrhp_ref: '78000528'
name: Holy Trinity Church
state: alaska
county: Juneau
city: Juneau
address: 325 Gold St.
gers_id: 1120ada8-f147-492e-af7d-88b6aa1d3eb1
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -134.40706032
lat: 58.30265876
eave_height_m: 5.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000528
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-d sculptor
  judge_agent: 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6
  fix_agent: 6c6bd4a1-43ce-4310-952a-8300edf5e647
  rejudge_agent: 38095a8f-44e4-4822-93de-9d174575d9a0
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -134.40706032
  lat: 58.30265876
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002f01536107cd60c08573b279c1264d40bdb502f908cd60c010632d99be264d400800338408cd60c0cf31207bbd264d4084d95fd108cd60c04cf7dfefbc264d40eee64e5506cd60c0d2bfc9dbb6264d40756671b504cd60c02a8991cab9264d405a89d40f05cd60c0a61a07a8ba264d40c0ca468c03cd60c0873da363bd264d4065be28e605cd60c0de9ed623c3264d406d6fb72407cd60c09dfd37e5c0264d402f01536107cd60c08573b279c1264d40
  bbox:
  - -134.4073453
  - 58.3024554
  - -134.4066831
  - 58.3028302
publishable: false
---

# 78000528 - Holy Trinity Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 3.5/4.0/3.5/4.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- "30 x 60 shingle-finish frame church, built in 1896... exceptionally high-pitched cedar-shaked roof... two naves each surmounted by a simple cross"
- "Graceful center-pointed Gothic tall narrow windows, five on each side and a trio in front, were of leaded stained glass"
- "Parish Hall which was built in 1956 to the east of the church, at a right angle"
- Photo p.1: dark shingle steep gable, Gothic trio, cross at ridge.

## Match decision

Point-in candidate d1d70ba5 (864m2 ML merge spanning church+neighbors) rejected for identity; chosen 1120ada8 named "Holy Trinity Church" (name-sim 1.00, edge 47.6m, 846m2 complex outline), footprintProblem=too-big. Church+hall modelled inside it.
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: steep-gabled church + right-angle parish hall.
2. Openings: five Gothic windows per side, front trio, doors, hall windows.
3. Materials/refinement: stone basement band, ridge crosses, entry hood/steps, chimney.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Dark stained shingle walls/roof, pale crosses. Eave 5.2m, ridge 11.4m.

## Gaps

- Complex footprint too-big; church/hall split approximate. Original burned 2006, rebuilt — nomination form modelled.
- Leaded stained glass as dark accent.

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 2e7c0c4f-c372-4fd7-9001-dd0f8d3175c6): massing/openings/features/materials/footprint 3.5 / 3.5 / 3.5 / 4.0 / 2.5, mean 3.40, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent 6c6bd4a1-43ce-4310-952a-8300edf5e647, did not judge): documented 30x60 ft church kept inside the too-big complex footprint; parish hall fenestration completed (5 per side + end windows/door), hall cut-stone basement band, low church-to-hall link added so the split reads; entry hood lowered/narrowed so the front Gothic trio is unobscured, nave crosses enlarged (still no steeple); Gothic openings proud with tracery, panelized walls, wall baseColorFactor so the dark stained-shingle walls render dark.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.5 (massing/openings/features/materials/footprint 3.5/4.0/3.5/4.0/2.5), footprintProblem `too-big`.
