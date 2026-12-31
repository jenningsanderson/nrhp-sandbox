---
nrhp_ref: '74000788'
name: Moorehead Stagecoach Inn
state: iowa
county: Ida
city: Ida Grove
address: Off U.S. 59
gers_id: b296d762-3a0b-4ead-9ac6-cd46c657308e
status: held
held_reason: independent re-judge stage-5 mean 3.10; see JUDGE.md Re-Judge
lon: -95.47927150
lat: 42.35431283
eave_height_m: 3.7
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000788
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 3.0, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: unsure-match
  held_reason: independent re-judge mean 3.10; see JUDGE.md
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.47927150
  lat: 42.35431283
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000007000000dec66647aade57c0f6effacc592d45407e703e75acde57c06bb8c83d5d2d45403c33c170aede57c0de9387855a2d4540603dee5badde57c0bbf1eec8582d4540aef4da6cacde57c079ce16105a2d4540d2fe0758abde57c0562c7e53582d4540dec66647aade57c0f6effacc592d4540
  bbox:
  - -95.479397
  - 42.354258
  - -95.479143
  - 42.354408
publishable: false
---

# 74000788 - Moorehead Stagecoach Inn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD** (independent judge mean 3.30). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first in iowa nps-cache,
sequential fetch, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

Begun 1856/completed 1863, 1.5-story L-shaped wood frame, 12 rooms, slight Gothic bargeboard on one gable end, diminutive second-story windows, simple original enframing, bluff on Timber Creek, Moorehead Pioneer Park. Photos: gable end 2 ground windows + small upper window, long low wing with porch, west/south views. Footprint pentagon is L rotated ~45 deg; modelled in 45-deg frame.

## Match decision / footprintProblem

Top candidate b296d762 (167.5 m2, 4.6 m, score 35.4) accepted: pentagon outline is the L-shaped plan rotated ~45 deg, modelled in a 45-degree frame (u extent -6.7..7.2, v -8.3..8.3). No nearer candidate (next 213 m). Anchor unverified; wing split follows outline notch.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts.
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date ticks, foundation. Candidate = stage 3, independently judged HELD (see JUDGE.md); stage 5 fix built, held pending re-judge.

## Palette / heights

Weathered pale wood frame/clapboard, dark shingle gable roofs, simple enframing. Eave 3.7 m, total 6.9 m (nomination dimensions where given, else photo proportion).

## Gaps

- 1974 deteriorated condition/restoration state unknown; porch extent photo-estimated; interior 12 rooms not modelled.
- Independent judge run 2026-12-31; see quality scores above, not fabricated.

## Independent judge (2026-12-31, did not sculpt)

Scores: massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0; mean 3.30. Verdict HELD. footprint_problem: unsure-match — Pentagon outline interpreted as L rotated ~45deg, score35.4, no nearer candidate; identity/orientation remain assumptive. Full critique/fix instructions in `JUDGE.md`: Best of tranche: L-shaped 1.5-storey wood-frame mass, porch wing, gable-end pair + diminutive upper window and regular dark sash read clearly. But render is roof-dominated: roof planes oversize/steep vs low long wing in photos, Gothic bargeboard absent, porch posts/roof junction crude, chimney thin, clapboard/weathering minimal and far wing openings sparse. Fix: lower/soften roof pitch and overhang, add bargeboard and simple enframing, regularise porch and all elevations, verify wing split/orientation against pentagon notch.

## Stage 5 fix (2026-12-31, held pending re-judge)

Roof pitch/overhang lowered and softened (ridges 6.2 m, overhang 0.22) so the low long wing reads as in photos; Gothic bargeboard ticks + apex pendants added on both gable ends; porch regularised with columns, rail and shed roof; all elevations given regular sash with simple enframing, far-wing openings filled in; clapboard lines on all faces; chimneys reduced. Wing split/orientation re-checked against pentagon notch (unchanged). Largest judge discrepancy addressed first; regular windows throughout, no bowtie/X openings. Not yet re-judged: status remains **HELD** with the stage-3 independent scores above; candidate = stage 5 (`rounds/stage-5.gltf`, `render.png` re-rendered).

## Re-Judge update (2026-12-31, independent, did not sculpt/fix)

Verdict **HELD**, mean 3.10 (massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 3.0); footprint_problem: unsure-match; status: held; publishable: false. Prior mean 3.30 (-0.20). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Largest discrepancy: Gable-end pair + diminutive upper window and regular sash read, but render remains roof-dominated/top-down: broad steep roof planes overwhelm the low 1.5-storey L wing in photos, porch is over-prominent, multiple chimney stacks are unevidenced in nomination/photos, and Gothic bargeboard is only token ticks. Pentagon-as-rotated-L identity/orientation remains assumptive. Fixes: Re-render at photo eye level, lower roof pitch/overhang further, remove/reduce unevidenced chimneys and porch bulk, strengthen bargeboard on the one documented gable; verify wing split/orientation against site/footprint notch. Regression/detail: Regression vs stage 3: massing/materials -0.5 each (roof dominance, invented chimneys/porch complexity, pale flat clapboard); openings regular, no bowtie/X. Complexity added without evidence is a defect. Evidence: nomination Text+Photos from iowa nps-cache, prior JUDGE.md, stage-5 render.png/candidate.gltf (candidate hash = rounds/stage-5.gltf). Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
