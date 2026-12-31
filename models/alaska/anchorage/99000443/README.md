---
nrhp_ref: '99000443'
name: Anchorage Hotel Annex
state: alaska
county: Anchorage
city: Anchorage
address: 330 E St.
gers_id: a14c79b4-2777-424c-913a-a36ae4de1232
status: finished
held_reason: null
lon: -149.89181939411765
lat: 61.21885143529412
eave_height_m: 11.0
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000443
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: d8a0a799
  rejudge_agent: 01bc377e-d08e-4625-8600-a605ccec0789
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.89181939411765
  lat: 61.21885143529412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000aae8b4138abc62c014f6a397079c4e403079a8128abc62c00335c698059c4e40073f16478abc62c06e75ef97059c4e40218fe0468abc62c0fe91335e049c4e40630b410e8abc62c0fe91335e049c4e407e5b0b0e8abc62c05853fe5a039c4e40d19e81478abc62c05853fe5a039c4e40ecee4b478abc62c05973db19019c4e403fa88b148abc62c05973db19019c4e40754820148abc62c0780888eefe9b4e401e81e4428abc62c0780888eefe9b4e4039d1ae428abc62c0916a33a9fc9b4e40a015bdf887bc62c0252a0aaafc9b4e40ba6587f887bc62c069b8b711059c4e405e5441fb87bc62c04332891f089c4e407b7b212e8abc62c0c6b4801a089c4e40b01bb62d8abc62c07f36cd96079c4e40aae8b4138abc62c014f6a397079c4e40
  bbox:
  - -149.8918798
  - 61.2186481
  - -149.891598
  - 61.2189979
publishable: true
---

# 99000443 - Anchorage Hotel Annex

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 50x130ft 3-story slot building, retail ground floor, hotel rooms above, corner of 4th Ave and E St
- Photos: Art Deco/Moderne facade with vertical piers/fins, regular upper windows, storefronts with awnings, corner tower element

## Match decision

candidate 1 (563m2/38.8x15.3m) at 11.8m chosen over 2783m2 merged candidate 0; documented 50x130ft slot building dimensions converge
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 3-story slot block on footprint with corner element.
2. Openings: retail storefronts, regular hotel windows.
3. Materials: tan stucco/concrete, vertical piers, sign band.

## Palette / heights

Wall [0.78, 0.72, 0.64, 1], roof [0.46, 0.44, 0.42, 1], accent [0.24, 0.26, 0.28, 1], texture stucco. Eave 11.0m, total 12.8m.

## Gaps

- Vertical fins simplified; corner element squared

## Judge reviews

Independent judge 97ac642f 2026-12-30 (JUDGE.md): HELD, mean 3.30 (massing/openings/features/materials/footprint 3.5/3.0/3.0/3.0/4.0), footprintProblem `none`. Stage-5 fix below addresses its largest discrepancy/fix instructions.

## Stage-5 fix (2026-12-30, judge 97ac642f)

Fins capped at the parapet with stepped Deco tops terminating in the parapet cap band (no stubs above the roof); rear windows regularised to the front bay rhythm (9 bays both floors); storefront awnings over the retail bays; slot massing and footprint kept.

Unaddressed / still open: Palette remains generic tan stucco; corner element still squared.

Panelized walls, proud-box openings, write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5). Candidate rebuilt no-arg and render-verified; saved as `rounds/stage-5.gltf`. Final independent re-judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/4.0), footprintProblem `none`.
