---
nrhp_ref: '97001584'
name: Sitka US Post Office and Court House
state: alaska
county: Sitka
city: Sitka
address: 100 Lincoln St.
gers_id: 006c8eab-af79-459b-bc29-bac5b7ba6d94
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: wrong-shape'
lon: -135.33879925
lat: 57.04896327272727
eave_height_m: 10.4
total_height_m: 10.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001584
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  footprint_problem: wrong-shape
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: wrong-shape'
  sculptor_agent: tranche-e sculptor
  judge_agent: d583e4d2-cdba-44df-9f89-068dd7e77bb1
  fix_agent: dfb60357-7d28-4e7a-a4c4-618092454f28
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -135.33879925
  lat: 57.04896327272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000014c7269ed8ea60c07d45121846864c400872f508daea60c013dd0e6844864c400508d5bcd9ea60c031b43a3943864c408bc6dadfd9ea60c0b408201043864c40fcb26ac6d8ea60c021b715b13e864c408ce953d8d6ea60c04411f7fd40864c40c877cebbd6ea60c0324ae18b40864c4027dfc72cd6ea60c004e621533e864c40b6b35483d5ea60c021414c1d3f864c40e61d4c2fd6ea60c0616c21c841864c409f2f078bd4ea60c07832eebc43864c402d4377a4d5ea60c00b84f81b48864c4004f2dbc6d5ea60c02398b4f347864c4021acc612d6ea60c0db41db2049864c401557957dd7ea60c070d9d77047864c40b82e466ed7ea60c094f7713447864c40b257699cd7ea60c0359314fd46864c4053211e89d7ea60c0b8b9e7af46864c402310afebd7ea60c0e8b34d3b46864c4044ef9e4dd8ea60c018aeb3c645864c40a325ea60d8ea60c000c8091346864c409d4e0d8fd8ea60c0a163acdb45864c4014c7269ed8ea60c07d45121846864c40
  bbox:
  - -135.3391156
  - 57.048777
  - -135.3384452
  - 57.0491067
publishable: false
---

# 97001584 - Sitka US Post Office and Court House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/3.0), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'flat roofed, two-story reinforced concrete building over partially exposed basement... measures 117 x 56 feet; upper floor 91 x 56 centrally placed'
- 'equal bays, fenestration in vertical recessed panels, decorative concrete spandrels'; Art Deco/Stripped Classical, piers, frieze/cornice
- Photo: white concrete block, tall vertical window bays, central stairs, lower side wings

## Match decision

City of Sitka Building 799m2 at 4.5m; footprint merges stepped main+upper floors/wings
footprintProblem: `wrong-shape` (judge-confirmed 2026-12-30).

## Stages

1. Massing: two-tier flat-roof concrete block, upper floor set back.
2. Openings: seven vertical recessed bays both floors, central entry/stairs.
3. Materials: smooth concrete, spandrel/cornice bands, dark glazing.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.85, 0.83, 0.79, 1], roof [0.42, 0.41, 0.4, 1], accent [0.16, 0.19, 0.22, 1], texture concrete. Eave 10.4m, total 10.9m.

## Gaps

- Merged stepped footprint simplified to documented 117x56 / 91x56 tiers

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent d583e4d2-cdba-44df-9f89-068dd7e77bb1): massing/openings/features/materials/footprint 2.5 / 3.0 / 2.5 / 3.0 / 2.5, mean 2.70, HELD, footprintProblem `wrong-shape`.

Stage 5 fix 2026-12-30 (fix agent dfb60357-7d28-4e7a-a4c4-618092454f28, did not judge): rebuilt as flat-roofed stepped tiers (117x56 ft lower, 91x56 ft upper centrally placed) with thin flat asphalt slabs, parapet/frieze/cornice bands, five recessed vertical bays on both floors with piers and decorative spandrels, central entry with lettering frieze and symmetrical stairs with cheek walls, basement lights; pitched-roof reading removed; proud openings, panelized walls, wall baseColorFactor; wrong-shape kept.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.0/3.5/3.0), footprintProblem `wrong-shape`.
