---
nrhp_ref: '70000918'
name: Chief Shakes Historic Site
state: alaska
county: Wrangell-Peterburg
city: Wrangell
address: Shakes Island
gers_id: 9891ced2-ff20-4d3d-892a-070df3155444
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -132.380783825
lat: 56.465683525
eave_height_m: 3.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000918
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -132.380783825
  lat: 56.465683525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dc27ec472f8c60c0f6bd3c539e3b4c4082d94ea5308c60c0ec7717de9b3b4c40387e4d7b2f8c60c0760b6eb5983b4c40ad1cb51d2e8c60c016116a2b9b3b4c40dc27ec472f8c60c0f6bd3c539e3b4c40
  bbox:
  - -132.38095092773438
  - 56.46559143066406
  - -132.380615234375
  - 56.46577072143555
publishable: false
---

# 70000918 - Chief Shakes Historic Site

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "dominated by a 1940 replica of an early 19th Century Tlingit community house... surrounded by nine totem poles"
- "massive posts and beams that support the cedar shake roof with its smoke hole and the heavy, adz-hewn planking that is the facade. A stylized raven on the front is unusual"
- Photo p.3: vertical plank facade behind totem poles, low roof. Photo p.5: painted raven screen with oval door opening.

## Match decision

Top candidate `9891ced2` (score 56.6, 2.0 m, name 'Chief Shakes' Tribal House', 13.9x13.2 m) accepted confident. footprintProblem: none (provisional). Complex flagged: nine totem poles are site features, not modelled.

## Stages

1. Massing: near-square clan house, gable roof ridge front-to-back.
2. Openings/features: painted front screen panel, oval door, corner posts, front beam.
3. Materials/refinement: smoke-hole curb, foundation band, facade battens.
5. Judge fix (stage 5): identity facade added: widened painted front screen with formline eye/ovoid motifs, true oval mouth door, carved houseposts flanking screen, smoke-hole curb + rim on ridge, cedar plank battens all sides, and nine representative totem poles in front as labelled site components (stacked figure segments, wing crossbars); invented foundation band removed. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Dark cedar plank walls, cedar-shake roof, dark red-brown screen. Eave 3.4 m, ridge 5.6 m (photo proportion).

## Gaps

- Totem poles/screen motifs are representative, not formline-accurate carvings; front screen is on the gable end and is foreshortened in the standard render angle (verified from front in a rotated check render). Footprint one-of-several (site).

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.20. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/2.5/3.0/3.5/3.0), footprintProblem `one-of-several`.
