---
nrhp_ref: '89001415'
name: Gilmore Building
state: alaska
county: Ketchikan Gateway
city: Ketchikan
address: 326 Front St.
gers_id: f2977f47-e9cf-48d4-9678-6f7d2c47a24c
status: finished
held_reason: null
lon: -131.64770636666665
lat: 55.342383649999995
eave_height_m: 11.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001415
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  footprint_problem: wrong-shape
  held_reason: null
  sculptor_agent: tranche-d sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -131.64770636666665
  lat: 55.342383649999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007e175badb87460c0dae55b1fd6ab4b4003d3c496b97460c0b19af8b4d4ab4b406ecb3626ba7460c0806c4892d6ab4b40b10408d5bc7460c0fa804067d2ab4b4088748934bb7460c0f0749dfcccab4b40c07f4e9cb77460c0356bdf92d2ab4b407e175badb87460c0dae55b1fd6ab4b40
  bbox:
  - -131.6480508
  - 55.3421932
  - -131.6474134
  - 55.3424857
publishable: true
---

# 89001415 - Gilmore Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/4.0/3.5/3.5/3.5), footprintProblem `wrong-shape`.

## Evidence (nomination Section 7, read; Photos viewed)

- "three-story reinforced concrete structure built on a reversed \"L\" plan... 71'-0\" wide and 91'-4\" deep"
- "ground floor contains three commercial storefronts that are sheltered by an overhanging canopy, with transom windows above each store"
- "second and third floors each contain three sets of four double hung windows... bracketed metal cornice... Spanish roofing tile... central third of the parapet is stepped with the words \"Gilmore Building\""
- Photo p.1: Front St facade with canopy, cornice, regular upper windows, vertical cafe sign.

## Match decision

Chosen f2977f47: point-in-footprint, score 90, 679m2 vs documented L-plan ~600m2; footprintProblem=none. Next candidate 30.5 at 9.5m rejected by margin.
footprintProblem: `none` (provisional, sculptor assessment).

## Stages

1. Massing: reversed-L three-story block, parapet roofs.
2. Openings: three storefronts+transoms, lobby door, 3x4 window sets on floors 2-3, rear/end windows.
3. Materials/refinement: canopy+brackets, cornice, stepped parapet+sign band, base band, chimney.

5. Judge fix (stage 5): rescaled to the documented 71ft x 91'-4in reversed L (shallow tailor/lobby leg NW, deep store/restaurant leg SE) with the base facing southwest to Front Street, storefront/transom and 3-sets-of-4 bay spacing tightened to the 21.6m facade, Spanish-tile colour confined to cornice band and parapet cap, undocumented chimney removed, sign band flush on the stepped parapet. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping. Judge-recommended footprintProblem wrong-shape noted here; index not edited by fixer.

## Palette / heights

Warm concrete, Spanish-tile red-brown cornice/roof accent, dark glazing. Eave 11m, parapet 12.4m.

## Gaps

- Tile rows approximated by cornice band; lettering as sign band only.
- Rear leg window rhythm inferred.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): FAIL/held, mean 3.1. Stage-5 fix above addresses its largest discrepancy/fix list. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/4.0/3.5/3.5/3.5), footprintProblem `wrong-shape`.
