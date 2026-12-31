---
nrhp_ref: '79003765'
name: Sons of Norway Hall
state: alaska
county: Wrangell-Peterburg
city: Petersburg
address: Indian St.
gers_id: 473fb3d0-e5ba-4fe2-b1ca-c614fe731d39
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-small'
lon: -132.95915455
lat: 56.8105907
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003765
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-small'
  sculptor_agent: e83475c1-e1cb-4f30-9afa-8b0a029b5d33
  judge_agent: 658966cf-3f6d-4f9a-84c5-029fad2bea6b
  fix_agent: null
  rejudge_agent: 42a3c9ce-71ab-4445-961a-a0634d1c1443
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -132.95915455
  lat: 56.8105907
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000064c0a3d7b09e60c03a162532bd674c40ca46318aaf9e60c07a13e8b8bf674c406c4320f2b19e60c0dcda1dadc5674c4007bd923fb39e60c09cdd5a26c3674c4064c0a3d7b09e60c03a162532bd674c40
  bbox:
  - -132.95938110351562
  - 56.810455322265625
  - -132.95892333984375
  - 56.810726165771484
publishable: false
---

# 79003765 - Sons of Norway Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "55' x 105' two and one-half story structure... built on pilings over Hammer's Slough. The large but moderately-sloped gambrel roof surfaces are pleasantly broken by two hipped dormers on each side of the lower roof slope"
- "Pastel-colored, Norwegian-motif fixed shutters which adorn all front and back windows... White-painted lateral wooden siding, two red-brick chimneys... roof is metal covered"
- "There are three doors at front, off the planking of Indian Street"
- Photo p.1: gambrel end facade over slough on pilings, dormers, side fire-escape stair, shuttered windows.

## Match decision

Assumptive: nearest candidate `473fb3d0` 29.6 m (score 10.4, unnamed, 27.0x12.9 m hall-scale), next candidate 270 m away; accepted flagged on Indian St/Hammer Slough scale convergence. Footprint smaller than nomination 55x105 ft (16.8x32.0 m): footprintProblem too-small (provisional). Model to footprint.

## Stages

1. Massing: 2.5-story hall raised on pilings, gambrel roof with pentagon end walls.
2. Openings/features: three front doors, front/back/side window rows, four hipped dormers, two chimneys.
3. Materials/refinement: pilings, front shutters, fire-escape walkway + rail.
5. Judge fix (stage 5): rebuilt to documented 55x105 ft anchored on footprint centroid: moderate gambrel slopes, two hipped dormers on EACH side lower slope, tall pilings over slough, white siding, regular shuttered front/back/side windows, three front doors, two red-brick chimneys, fire-escape walkway + external stair, flagpole mast. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping and tan-wall rendering in centroid-sorted viewers.

## Palette / heights

White lateral siding, dark metal gambrel roof, cream shutters (pastel approx.). Eave 7.6 m, ridge 11.8 m (photo proportion).

## Gaps

- Footprint too-small vs documented dims remains recorded (identity plausible-not-confirmed, nearest-by-far on Indian St); model now exceeds outline to documented size.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): HELD, mean 2.30. Stage-5 fix above addresses its largest discrepancy/fix instructions. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 2.9 (massing/openings/features/materials/footprint 3.0/3.5/2.5/3.5/2.0), footprintProblem `too-small`.
