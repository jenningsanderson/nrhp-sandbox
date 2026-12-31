---
nrhp_ref: '79000413'
name: Sitka Pioneers' Home
state: alaska
county: Sitka
city: Sitka
address: Katkian Ave. and Lincoln St.
gers_id: 20703ef7-4ec6-4e67-829f-d2269c6d440e
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -135.33776113095237
lat: 57.05002182857143
eave_height_m: 10.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000413
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.33776113095237
  lat: 57.05002182857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002b00000090d6bdbacfea60c0dd859cad72864c4078d90af5cfea60c007a9256772864c40086c184fceea60c04cf84ac56b864c404caebdaaceea60c01cea77616b864c404f609566ceea60c0e1eb6b5d6a864c4082093774ceea60c0d6b37b4d6a864c40343edd8aceea60c0d0807a336a864c40517cc6cfd0ea60c0f9cbdd9d6b864c404a5d328ed1ea60c05e914e136c864c403e5354a2d1ea60c0aba45f6c6b864c406b0e10ccd1ea60c0237fd5366a864c403ec681fcd1ea60c0e2f1a3d068864c40d39c610fd2ea60c05fb7634568864c40e9047e9ed0ea60c03624496b67864c407b9f4f89d0ea60c084937e0c67864c401e04d31fd0ea60c001b562c966864c406cb823f7cfea60c0369a12ff66864c40dac12dc4cfea60c0baeef7d566864c4057e31181cfea60c01fbaa0be65864c408179c894cfea60c0ae4676a565864c4037323443cfea60c00eb10b5064864c4084b872f6ceea60c0cd51ec0d63864c4096c73fd8ceea60c0a400513063864c4058b89b96ceea60c0c80a7e1b62864c40c30fcea7ceea60c0570d1d9661864c4049ced3caceea60c04ba71a6261864c406f6d97ecceea60c052989c7f60864c40ba2af5d1ceea60c07b8d131560864c403d372339cfea60c0ad4b32175d864c40073b6af1ceea60c0a1e52fe35c864c4076d14664ceea60c018d412865c864c403d5464becdea60c000080e1e5c864c40deef0687cdea60c001dafbf95b864c40b55cecacccea60c027cbff9a62864c406bb93313ccea60c026b15a4f63864c403003df7ecaea60c0cc03fd2a65864c4027a83c15cbea60c024e7696567864c407106da78cbea60c0596abddf68864c403ee4d29dccea60c045bf11386d864c40e1287975ceea60c0f4c1323674864c40191c25afceea60c0b3a492f073864c40a5695034cfea60c0a7b4595073864c4090d6bdbacfea60c0dd859cad72864c40
  bbox:
  - -135.3381421
  - 57.0496819
  - -135.3372187
  - 57.0504215
publishable: false
---

# 79000413 - Sitka Pioneers' Home

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'reinforced concrete with a tile roof... three story building plus a full basement'; 69,479 sq ft total
- 'Two additional two-story structures... stucco finished on solid concrete base' (manager residence, nurses building)
- Photo: white three-story block with dormered tile/mansard roof behind Prospector statue, regular windows

## Match decision

named Sitka Pioneer Home point-in-footprint 1798m2 merged complex outline; main 3-story home modeled, ancillary structures flagged
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: long three-story concrete block, steep tile hip/mansard roof.
2. Openings: fourteen-bay fronts, three floors, central entry porch.
3. Materials: white concrete, tile roof, dormers, cornice band.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.86, 0.84, 0.8, 1], roof [0.52, 0.36, 0.28, 1], accent [0.18, 0.2, 0.22, 1], texture concrete. Eave 10.2m, total 13.2m.

## Gaps

- Merged complex footprint; main block dimensions approximated inside footprint, two ancillary buildings + statue not modeled

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 2.5 / 2.5 / 2.5 / 3.0 / 1.5, mean 2.40, HELD, footprintProblem `too-big`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): main home rebuilt with central and end pavilions projecting from the front, cross-gable tile roofs over pavilions, stepped front massing, larger regular windows over three storeys plus basement windows, cornice, central entrance porch/steps; ancillary manager/nurses structures flagged separately in README (not modelled); proud openings, panelized walls, wall baseColorFactor; too-big kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.0/3.0/3.5/2.0), footprintProblem `too-big`.
