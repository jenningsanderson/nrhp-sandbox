---
nrhp_ref: '80000751'
name: St. Nicholas Chapel
state: alaska
county: Bristol Bay
city: Nondalton
address: In Nondalton
gers_id: 356541c7-7aa4-4de8-a74d-5a60a019337a
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -154.848511675
lat: 59.9731892
eave_height_m: 3.4
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000751.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000751.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000751
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -154.848511675
  lat: 59.9731892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c3633f8b255b63c0cdf3966192fc4d40e98601a6275b63c0c644944094fc4d40d65d8f78285b63c039ded38b90fc4d4096ea025e265b63c0408dd6ac8efc4d40c3633f8b255b63c0cdf3966192fc4d40
  bbox:
  - -154.84869384765625
  - 59.97310256958008
  - -154.84832763671875
  - 59.97328186035156
publishable: false
---

# 80000751 - St. Nicholas Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "The basic floor plan is rectangular, 37' in length and 25' in width, with a truncated octagonal extension at the east (altar) end, and a 10' deep by 12' wide entry vestibule at the west end"
- "The roof is a low angle gable, with a three-sided truncated pyramid shape at the east (altar) end... Two crosses adorn the roof ridge line"
- "the entire building, including the two roofs... are sheathed in corrugated metal"
- Photo p.1: galvanized corrugated walls/roof, white-trimmed windows (4 south), octagonal altar end, open bell frame on west roof, cross on ridge.

## Match decision

Top candidate `356541c7` (score 57.4, 7.6 m, name-exact 'St. Nicholas Chapel') accepted for identity, but outline is 15.7x13.7 m / 216 m2 vs nomination c.14.5x7.6 m: footprintProblem too-big (provisional). Model built to nomination dimensions centred in footprint.

## Stages

1. Massing: vestibule, nave, truncated-octagonal altar prism, gable + pyramid altar roofs.
2. Openings/features: irregularly spaced side windows, west door/steps, open bell frame with bell.
3. Materials/refinement: metal skirt bands, two ridge crosses, stovepipe.
5. Judge fix (stage 5): documented 37x25 ft nave + truncated-octagonal altar + 10x12 ft vestibule inside oversize footprint, corrugated-metal grey walls AND roof, lower-angle gable/altar pyramid, four irregularly-placed windows per side as photo, open bell frame with cone bell, invented skirt bands and stovepipe removed. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

Galvanized corrugated metal walls/roof (light gray), dark windows, cream trim. Eave 3.4 m, ridge cross 6.3 m (photo proportion).

## Gaps

- Footprint too-big (216 m2 vs c.110 m2 building) remains recorded; model occupies documented dims at footprint centre, so footprint fit stays low until outline improves.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.40. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.
