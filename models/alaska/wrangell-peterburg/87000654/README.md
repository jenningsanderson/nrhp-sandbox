---
nrhp_ref: '87000654'
name: Saint Philip's Episcopal Church
state: alaska
county: Wrangell-Peterburg
city: Wrangell
address: 446 Church St.
gers_id: 34b49708-5fd6-46c1-b190-9e6ab33dc48d
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -132.37994995833333
lat: 56.47254265
eave_height_m: 3.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000654
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -132.37994995833333
  lat: 56.47254265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000083bef4f6278c60c032c7f2ae7a3c4c4030f14751278c60c0aa59b1097a3c4c406fec7eba268c60c0736891ed7c3c4c40931e8656278c60c0969a98897d3c4c407bc5ae48278c60c0ae388bcd7d3c4c4056702eb4298c60c09504f236803c4c40617770662a8c60c09cb92ccb7c3c4c40bbd97ae1298c60c0c07ba2467c3c4c40d6404ef3298c60c04aa764ef7b3c4c408c417111298c60c0e557bd0d7b3c4c40cadde7f8288c60c0085cb2857b3c4c40f41a16fe278c60c0c758b78b7a3c4c4083bef4f6278c60c032c7f2ae7a3c4c40
  bbox:
  - -132.38018798828125
  - 56.47247314453125
  - -132.3797149658203
  - 56.47266387939453
publishable: false
---

# 87000654 - Saint Philip's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "single story wood frame building is 50 feet long and 30 feet wide... 8" drop siding and corner boards painted white. All windows are wood sash, double-hung, two-over-two, with dark brown sashes and trim"
- "'T' shaped floor plan... cross gable roof and bell tower. The front facade... three bays. The center bay contains a four-cornered arch with a recessed double door entrance. Above this bay is a gabled pediment with fish scale shingles in the tympanum; it is topped with a simple wooden cross"
- "octagonal bell tower, with arched openings in the white barrel and a tall, shingled cap, is perched on the intersecting hip and ridge lines"
- "three arched stained glass windows were added to the rear gable" (1939)
- Photos #2-3: white church, arched entry, fishscale pediment, octagonal tower with tall spire, dark-trim windows.

## Match decision

Assumptive: nearest candidate `34b49708` 14.5 m (score 25.5, unnamed, complex 25.0x13.9 m outline) accepted flagged; outline appears merged with adjacent parish buildings: footprintProblem one-of-several (provisional). Model to nomination 50x30 ft T plan inside outline. 'Saint Rose of Lima Church' candidate 212 m explicitly rejected.

## Stages

1. Massing: nave block + front cross-gable bay, octagonal bell tower with tall cap.
2. Openings/features: arched entry/steps, front/side windows, rear gothic stained-glass trio, tower openings.
3. Materials/refinement: foundation bands, pediment + spire crosses, chimney.
5. Judge fix (stage 5): documented 50x30 ft T plan inside merged-complex footprint (nave 15.24 m, total depth incl. front cross-arm 9.2 m), white siding/dark trim, three-bay front with four-cornered arch + recessed double door, fish-scale pediment courses + cross, octagonal tower with arched openings and tall shingled cap, regular 2-over-2 windows, rear stained-glass trio, black foundation bands replaced. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

White drop siding, dark shingle roof, dark brown trim. Eave 3.6 m, spire cross 10.3 m (photo proportion).

## Gaps

- Merged footprint one-of-several/too-big remains; front orientation assumed within complex. Fish-scale is stepped courses, not scale texture.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.30. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 3.5/3.5/3.5/4.0/2.0), footprintProblem `one-of-several`.
