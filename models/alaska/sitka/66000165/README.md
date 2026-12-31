---
nrhp_ref: '66000165'
name: St. Michael's Cathedral
state: alaska
county: Sitka
city: Sitka
address: Lincoln and Maksoutoff District,
gers_id: 412e05e4-8b6e-413f-ab0d-56932b875f25
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -135.33539876875
lat: 57.050029125
eave_height_m: 7.5
total_height_m: 18.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000165
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.33539876875
  lat: 57.050029125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000006ec89aecbaea60c06a11f6926b864c4061cf8d9fbcea60c035d6598869864c4076a73b4fbcea60c071f4424b68864c40f0e599f2bcea60c066d6f78667864c40abff18dfbcea60c0e9fcca3967864c40631f09a0bdea60c07270445266864c4001518b1cbdea60c09133034b64864c40f02d5162bcea60c0cc03fd2a65864c401d8de843bcea60c0144031b264864c407cddd8a2bbea60c0611ff87365864c40ebb8d04bbbea60c0970ae01c64864c40fdb6cc8eb9ea60c0847f113466864c40c88965e9b9ea60c0304d6c9967864c402df64d50b9ea60c08331225168864c40f42d1801baea60c0115663096b864c402481069bbaea60c029b2d6506a864c406ec89aecbaea60c06a11f6926b864c40
  bbox:
  - -135.3356476
  - 57.0499302
  - -135.3351213
  - 57.0501579
publishable: false
---

# 66000165 - St. Michael's Cathedral

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.0/3.0), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'cathedral is 67 feet in facade by 96 feet 8 inches in depth... painted light blue-grey, with white trim'
- '40 foot belltower topped by a cupola with eight arched openings... needle-like dome and three-bar Orthodox cross'; 'green domes'
- 'octagonal dome, each side having a window'; cruciform plan with side chapels

## Match decision

named cathedral point-in-footprint 464m2 cruciform outline; footprint merges nave/chapels/belltower
footprintProblem: `wrong-shape` (judge-confirmed 2026-12-30).

## Stages

1. Massing: cruciform nave+chapels from footprint outline, west belltower block.
2. Openings: tall arched nave/chapel windows, west double doors.
3. Materials: light blue-grey walls, white trim, green domes/cupola with Orthodox crosses.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.62, 0.72, 0.78, 1], roof [0.25, 0.45, 0.35, 1], accent [0.15, 0.2, 0.22, 1], texture siding. Eave 7.5m, total 16.5m.

## Gaps

- Domes approximated with octagonal drums/cones (no onion profile primitive); belltower arched openings simplified

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 2.5 / 2.5 / 2.5 / 3.0 / 3.0, mean 2.70, HELD, footprintProblem `wrong-shape`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): nave/chapels/apse, central dome and belltower rebuilt as separate masses: lathed hemispherical dome on octagonal windowed drum with onion cupola, tall 40 ft belltower shaft with octagonal cupola (8 arched openings), balustrade, lathed needle dome, clock face, three-bar crosses, tall arched chapel/nave windows, white cornice/pilasters, dark shingle nave roofs vs green domes; proud openings, panelized walls, wall baseColorFactor; wrong-shape and anchor unverified kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.0/3.0/3.5/3.0/3.0), footprintProblem `wrong-shape`.
