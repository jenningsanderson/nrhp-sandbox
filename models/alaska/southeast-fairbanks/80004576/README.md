---
nrhp_ref: '80004576'
name: Steele Creek Roadhouse
state: alaska
county: Southeast Fairbanks
city: Eagle
address: Fortymile River
gers_id: b24931dc-498c-4836-906d-875cd91bb0d6
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -141.286197575
lat: 64.27090945
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004576
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -141.286197575
  lat: 64.27090945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c4060b2729a961c0f7990ef8571150409ab2d30f2aa961c06e15c44057115040bc557ce827a961c0bd5c1f3155115040cb59e9ff26a961c045e169e855115040c4060b2729a961c0f7990ef857115040
  bbox:
  - -141.28640747070312
  - 64.27082061767578
  - -141.28599548339844
  - 64.27099609375
publishable: false
---

# 80004576 - Steele Creek Roadhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "The roadhouse measures fifty feet, east to west, and is twenty five feet wide... originally a one story structure completed in 1898. A second story was added" c.1910
- "constructed in the notch and saddle fashion using spruce logs of nine to twelve inches in diameter"; "The roof is tin"; cement chinking
- "Two lean-to type, one story log additions... One is located on the south side, measuring 20'x12', while the other is a continuation of the first story on the west side. It measures 15'x25'"
- "A door opens from the east wall to a six foot wide porch, running the width of the house"
- Photo p.1: long two-story log block, low tin gable roof, south lean-to with shed roof, east porch posts

## Match decision

Nearest candidate b24931dc, 38.1 m from NRHP point, 137.3 m2, 18.9 x 7.2 m. Beyond the 25 m assumptive rule, but size converges with the documented 50 x 25 ft two-story log roadhouse plus 15 ft west first-story continuation (~65 ft overall) at a remote river-mouth site with an imprecise locator point; accepted flagged unsure-match. Other candidates are smaller cabins 53-67 m away (the three other log cabins in the text).

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

Spruce log walls (brown), tin roof (light grey). Eave 5.4 m, ridge 7.6 m; lean-tos 2.6 m.

## Gaps

- Match is size-convergence only at 38 m; identity unconfirmed (unsure-match).
- Window positions sparse in evidence; inferred from Photo p.1.
- Stage 5: Additions exceed the footprint ring at documented dimensions (deliberate, noted); identity remains unsure-match at 38.1 m.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 3.5 / openings 3 / features 3 / materials 3 / footprint 2.5, mean 3.00, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `unsure-match`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): log walls darkened (judge: pale vs log) with log-course banding extended to the west continuation and lean-to; massing set to documented dimensions throughout (50x25 ft main block, 15x25 ft west continuation, 20x12 ft south lean-to, 6 ft east porch) -- total length now exceeds the 18.9 m ring and the additions spill beyond it, explicitly noted; sash regularized to a uniform rhythm both floors; `unsure-match` flag kept, riverbank position not independently verified in this round. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/2.5), footprintProblem `unsure-match`.
