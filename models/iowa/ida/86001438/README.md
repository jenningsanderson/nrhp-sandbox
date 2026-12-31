---
nrhp_ref: '86001438'
name: Waveland Round Barn
state: iowa
county: Ida
city: Cushing
address: Off US 20
gers_id: aeda8320-7c4a-45ec-b1ce-9561c4526e1f
status: held
held_reason: independent re-judge stage-5 mean 3.00; see JUDGE.md Re-Judge
lon: -95.70297200
lat: 42.49607875
eave_height_m: 8.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001438.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001438.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001438
quality:
  verdict: HELD
  score: 3.00
  mean: 3.00
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: wrong-shape
  held_reason: independent re-judge mean 3.00; see JUDGE.md
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.70297200
  lat: 42.49607875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000efaeb321ffec57c0ae9ae7887c3f4540e48233f8fbec57c06dab59677c3f45408b51d7dafbec57c0ff243e77823f4540957d5704ffec57c011902fa1823f4540efaeb321ffec57c0ae9ae7887c3f4540
  bbox:
  - -95.703072
  - 42.495984
  - -95.702872
  - 42.496174
publishable: false
---

# 86001438 - Waveland Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD** (independent judge mean 2.80). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first in iowa nps-cache,
sequential fetch, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1900 (inventory), unusual barn: large round central section 3 stories, main-entrance section with gable-roof hay dormer projecting flush with exterior walls of wing shed surrounding central section (encircling-wing type), vertical wood siding upper walls, WAVELAND sign band + small square upper windows in 1982 photo to northwest. ML footprint is rectangle around round barn, not the round plan.

## Match decision / footprintProblem

Point-in-footprint candidate aeda8320 accepted, BUT footprintProblem: ML outline is a 16x21 m rectangle (327.3 m2) around a round barn - it is not the round plan. Modelled inside it: encircling wing shed cylinder r7.4 m, 3-story round central section r5.0 m, entrance section SE flush with wing wall. Coordinator: record footprintProblem (rectangular ML outline vs round plan) in index.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts.
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date ticks, foundation. Candidate = stage 3, independently judged HELD (see JUDGE.md); stage 5 fix built, held pending re-judge.

## Palette / heights

Dark red vertical wood siding upper walls, dark conical caps, pale WAVELAND sign band. Eave 8.8 m, total 11.2 m (nomination dimensions where given, else photo proportion).

## Gaps

- Only one small exterior photo (1982, to northwest) + inventory text; entrance azimuth, diameters and heights estimated; sign lettering as ticks.
- Independent judge run 2026-12-31; see quality scores above, not fabricated.

## Independent judge (2026-12-31, did not sculpt)

Scores: massing 3.5, openings 2.5, features 2.5, materials 3.0, footprint fit 2.5; mean 2.80. Verdict HELD. footprint_problem: wrong-shape — ML footprint is 16x21m rectangle around a round barn, not the round plan; model inset inside it, diameters/azimuth estimated. Full critique/fix instructions in `JUDGE.md`: Encircling-wing + round central tiers are recognisable and red vertical siding is right, but central roof is a wide flat conical disc, tiers too drum-like/tall vs 1982 photo, WAVELAND sign floats/protrudes as a white plank, entrance section/hay dormer not legible and its door is bowtie/X, windows sparse floating rectangles. Fix: reshape central roof to photo hip/cone pitch and diameter, flush sign band with small square upper windows, build entrance section flush with wing wall + gable hay dormer and regular barn door, add vertical siding rhythm.

## Stage 5 fix (2026-12-31, held pending re-judge)

Central roof reshaped to a steeper, narrower conical cap (eave 8.0 m, cap to 11.2 m) and tiers shortened so they read less drum-like; WAVELAND sign rebuilt as a flush curved sign band following the central cylinder with letter ticks, small square upper windows around it; entrance section rebuilt flush with the wing wall with gable hay dormer/hay door and a regular panelled barn door (no bowtie/X); wing/central windows regular tangent sash; vertical siding rhythm ticks on wing and central section. Largest judge discrepancy addressed first; regular windows throughout, no bowtie/X openings. Not yet re-judged: status remains **HELD** with the stage-3 independent scores above; candidate = stage 5 (`rounds/stage-5.gltf`, `render.png` re-rendered).

## Re-Judge update (2026-12-31, independent, did not sculpt/fix)

Verdict **HELD**, mean 3.00 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.5); footprint_problem: wrong-shape; status: held; publishable: false. Prior mean 2.80 (+0.20). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Largest discrepancy: Encircling wing + round 3-storey centre, steeper conical cap, flush WAVELAND band and entrance/hay dormer now read, but sign band renders as X/diamond ticks, windows remain sparse, entrance/barn door are dark merged strips, and wing roof segmentation is crude vs the single 1982 photo. Rectangular 16x21 m ML outline is not the round plan (60 ft diameter boundary), so footprint fit stays below gate. Fixes: Make sign lettering legible without X ticks, regularise entrance/hay door and tangent windows, smooth wing shed roof; rematch/record round footprint or keep wrong-shape gate explicit. Regression/detail: Improved openings/features (+0.5 each, regular door/windows, flush sign/entrance); massing/materials unchanged. X-tick sign is a detail regression risk, not window bowtie. Evidence: nomination Text+Photos from iowa nps-cache, prior JUDGE.md, stage-5 render.png/candidate.gltf (candidate hash = rounds/stage-5.gltf). Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
