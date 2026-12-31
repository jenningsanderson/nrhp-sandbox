---
nrhp_ref: '76002280'
name: Storehouse No. 4
state: alaska
county: Prince of Wales-Outer K.
city: Hyder
address: International St.
gers_id: 1c17961c-519d-48b3-8a3e-8f972b3868a1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -130.01781075
lat: 55.91195045
eave_height_m: 2.44
total_height_m: 3.67
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76002280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76002280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76002280
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -130.01781075
  lat: 55.91195045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f422c962914060c077b00ffcb9f44b4024be6e6c914060c0db1324b6bbf44b40260eea6c924060c017a29e99bbf44b40f7724463924060c0b33e8adfb9f44b40f422c962914060c077b00ffcb9f44b40
  bbox:
  - -130.01788330078125
  - 55.91191482543945
  - -130.0177459716797
  - 55.91197967529297
publishable: false
---

# 76002280 - Storehouse No. 4

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "of rubble masonry laid with Portland cement mortar... interior dimensions are 10 by 15 by 8 feet in the clear, and it is surmounted by a hip-roof with a pitch of 2 on 3 and a 5-foot ridge. This roof is covered with cedar shingles"
- "At one end of the building is a door 6 by 6 1/2 feet in the clear, and at the opposite end a window 2 by 3 feet in the clear"
- "dressed stone... inscription: U.S. PROPERTY / DO NOT INJURE"
- "original cedar shingle roof... now has damaged sheet tin covering" (1975)
- Photo p.1: small rubble-stone building, hip roof, door in end wall, rocky shore setting.

## Match decision

Explicit reassignment: candidate `1c17961c` named exactly 'Storehouse No. 4' 280.6 m from NRHP point (name-sim 1.00) accepted; NRHP point treated as in error, nearer unnamed candidate rejected. Outline 7.6x5.8 m vs exterior c.5.2x3.7 m: footprintProblem too-big (provisional). Model to nomination dims centred in outline.

## Stages

1. Massing: masonry box, 2-on-3 hip roof with 5 ft ridge.
2. Openings/features: 6x6.5 ft end door, 2x3 ft opposite window.
3. Materials/refinement: foundation band, inscription stone plaque, entry step.
5. Judge fix (stage 5): documented c.12x17 ft exterior on named footprint anchor: rubble-stone coursing texture, legible 6x6.5 ft end door with dressed lintel, 2x3 ft window at opposite end with lintel/sill, enlarged dressed inscription stone with inscription lines by door, corner quoins, 2-on-3 hip pitch with 5 ft ridge, flagstaff/monument post (site feature, photo). Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Gray rubble masonry (ashlar texture), weathered tin/shingle hip roof. Eave 2.44 m (8 ft), total 3.67 m from nomination pitch.

## Gaps

- Footprint too-big (7.6x5.8 m outline) and 281 m point-error reassignment remain recorded; inscription text itself not rendered; door-end orientation assumed.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 1.60. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/4.0/3.5/3.5/2.0), footprintProblem `too-big`.
