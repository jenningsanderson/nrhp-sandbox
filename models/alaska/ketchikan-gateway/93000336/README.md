---
nrhp_ref: '93000336'
name: The Star
state: alaska
county: Ketchikan Gateway
city: Ketchikan
address: 5 Creek St.
gers_id: bcc92b9f-41bc-41e2-aa6e-3ebc93dd0ab8
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -131.64118485454546
lat: 55.34272755454546
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000336
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-d sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -131.64118485454546
  lat: 55.34272755454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000007801405f847460c049da8d3ee6ab4b4079454b79887460c0879455c7e0ab4b4044abeeec867460c04314ddc4daab4b4027f49fda857460c066bcadf4daab4b4033fe7dc6857460c0b5a7e49cd8ab4b4027e03202857460c0a5a487a1d5ab4b40114eb0a4817460c0fc67171ddaab4b40fb13a639837460c01697f441e0ab4b4049cb924a827460c004f8b880e1ab4b406121ce1e837460c0859c52b9e4ab4b40a5bf97c2837460c05c0938dfe3ab4b407801405f847460c049da8d3ee6ab4b40
  bbox:
  - -131.6416594
  - 55.342457
  - -131.6408256
  - 55.342964
publishable: false
---

# 93000336 - The Star

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- "large two-story rectangular building measuring 62 by 30 feet with shiplap siding... on pilings over Ketchikan Creek"
- "originally... 21 by 30 foot gabled two-story building. A two-story flat roofed addition... A hipped roof, added in the late 1920s, provided attic space"
- "addition at ground floor begins approximately five feet south of the original building, creating an umbrage porch"
- Photo p.1: Creek St boardwalk houses over the creek, The Star among the largest.

## Match decision

Chosen bcc92b9f nearest at 5.4m (score 34.6) but 1,609m2 merged boardwalk block vs documented 173m2; footprintProblem=too-big. Smaller Creek St footprints (105-120m2) are 57m+ away and unidentifiable as #5. Model placed at the NRHP-point end of the merged footprint; anchor unverified.
footprintProblem: `too-big` (provisional, sculptor assessment).

## Stages

1. Massing: original block + south addition under one hipped roof, raised on pilings.
2. Openings: 1/1 sash rows per Section 7 south/west/north elevations, boardwalk door.
3. Materials/refinement: pilings, umbrage porch+columns, skirt band, chimney.

5. Judge fix (stage 5): projecting canopy deck removed and replaced by the recessed west umbrage porch (addition ground floor set back 2.6m, second floor over, columns at the west edge, recessed door), openings rebuilt elevation-by-elevation from Section 7 continuation (south pair+single, west pair-over-pair, north single/pair/singles, east pair/thirds/doors), gable return and east bathroom extension with closed gable and bracket shed porches added, hip steepened, ridge chimneys documented from the creek photo. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping. Merged footprint remains too-big; position/anchor within the block unverified.

## Palette / heights

Weathered shiplap tan-gray, dark wood-shingle hip roof. Eave 6.2m, ridge 9.0m.

## Gaps

- Merged footprint too-big: exact position/orientation within block approximate.
- Removed bay window not modelled (documented removed); colors from B/W photo + shiplap.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): FAIL/held, mean 2.8. Stage-5 fix above addresses its largest discrepancy/fix list. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.0/2.0), footprintProblem `too-big`.
