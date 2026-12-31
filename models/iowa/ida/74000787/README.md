---
nrhp_ref: '74000787'
name: Ida County Courthouse
state: iowa
county: Ida
city: Ida Grove
address: 401 Moorehead St.
gers_id: c4a08efb-c462-49eb-958c-ac25241f29d1
status: held
held_reason: independent re-judge stage-5 mean 3.30; see JUDGE.md Re-Judge
lon: -95.46778926
lat: 42.34204553
eave_height_m: 8.8
total_height_m: 21.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000787
quality:
  verdict: HELD
  score: 3.30
  mean: 3.30
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: independent re-judge mean 3.30; see JUDGE.md
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.46778926
  lat: 42.34204553
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000170000004e3ee2fcf2dd57c0c9edf208c92b454030534953f3dd57c0c3e80313c92b4540dd820074f3dd57c0354ef9c6c62b4540011764cbf2dd57c006402663c62b45401f752acff2dd57c0a11e91a5c52b4540b4ad669df1dd57c053252598c52b454067cb03a2f1dd57c00d1d3ba8c42b45406e0a75a2eedd57c0cb2dad86c42b45405ccd959ceedd57c06b9505b8c52b4540f233e48eeddd57c0481b47acc52b45409e35898beddd57c07d8a2d4ec62b45407b1a8b01eddd57c06b4d4e48c62b4540ce01ddf2ecdd57c0f29ab22ec92b454081a9b063eddd57c022a98592c92b4540807566cceedd57c0c3a04ca3c92b4540a4d81bc6eedd57c0150f39c7ca2b45406e07d968efdd57c051cbc5ceca2b4540bb4560acefdd57c080d99832cb2b4540f0cb4f60f0dd57c02d095053cb2b45407203f4b1f1dd57c05d03b6deca2b4540967db2bdf1dd57c0876ef607ca2b454078a686ecf2dd57c0879c082cca2b45404e3ee2fcf2dd57c0c9edf208c92b4540
  bbox:
  - -95.4679842
  - 42.341935
  - -95.4675872
  - 42.3421425
publishable: false
---

# 74000787 - Ida County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD** (independent judge mean 3.00). Nomination
Text+Photos PDFs digitized and read/viewed (cache-first in iowa nps-cache,
sequential fetch, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

Built 1883, part-Gothic/part-Italianate 2-story brick, irregular plan from pavilions + large square tower, hip roof, decorative wood brackets + dentilation, tower high-pitched Gothic roof, tall slender regularly spaced windows with ornamental stone headings, stone sills + story-level bands, basement jail cells, courtroom 2nd floor. Photos: west main entry + tower, south face long elevation, tower detail with arched window + bracketed eaves.

## Match decision / footprintProblem

Named match 'Ida County Courthouse', 0.4 m, score 64.6 - identity confirmed. Irregular pavilion footprint (548.7 m2, ~32.6x23 m) modelled as the plan polygon itself; hip roof is an inset approximation over pavilions, tower placed at west end per west-entry/tower photos. No footprintProblem beyond roof-over-pavilions approximation.

## Stages

1. Massing: footprint-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts.
3. Materials/refinement: bands, coursing/clapboard lines, brackets, sign/date ticks, foundation. Candidate = stage 3, independently judged HELD (see JUDGE.md); stage 5 fix built, held pending re-judge.

## Palette / heights

Red brick, stone headings/sills/story bands, dark hip + high-pitched tower roofs. Eave 8.8 m, total 18.2 m (nomination dimensions where given, else photo proportion).

## Gaps

- Roof cresting missing in nomination and not modelled; exact pavilion roof junctions approximated; tower height photo-proportioned.
- Independent judge run 2026-12-31; see quality scores above, not fabricated.

## Independent judge (2026-12-31, did not sculpt)

Scores: massing 3.0, openings 2.5, features 2.5, materials 3.5, footprint fit 3.5; mean 3.00. Verdict HELD. footprint_problem: none — Named match 0.4m score64.6, irregular pavilion footprint modelled as plan; no footprint problem beyond roof approximation. Full critique/fix instructions in `JUDGE.md`: Brick 2-storey mass and west tower present and footprint plan is used, but tower roof is a squat pyramid, not the high-pitched Gothic spire dominating photos; main hip is an oversized flat slab swallowing pavilion relief/brackets/dentilation. Windows small bowtie/X forms, not tall slender regularly spaced sash with ornamental stone headings/bands; west entry steps/porch not legible. Fix: raise tower to steep Gothic spire proportion, break hip over pavilions with bracketed eaves, regular tall sash with stone headings/sills/story bands, clarify west entry.

## Stage 5 fix (2026-12-31, held pending re-judge)

Tower raised to a steep Gothic spire (upper tower stage, bracketed eaves, spire to 21.0 m + finial 21.7 m) dominating as in photos; main hip slab broken into inset main hip plus separate pavilion hip caps over south/east/north projections with bracketed eaves; all windows tall slender regular segmental-arch sash with stone hoodmolds/sills and story bands (no bowtie/X); west entry given porch slab, columns, shed roof and wide steps. Largest judge discrepancy addressed first; regular windows throughout, no bowtie/X openings. Not yet re-judged: status remains **HELD** with the stage-3 independent scores above; candidate = stage 5 (`rounds/stage-5.gltf`, `render.png` re-rendered).

## Re-Judge update (2026-12-31, independent, did not sculpt/fix)

Verdict **HELD**, mean 3.30 (massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5); footprint_problem: none; status: held; publishable: false. Prior mean 3.00 (+0.30). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Largest discrepancy: Steep Gothic tower spire, tall regular sash with stone bands and bracketed eaves now read, but main roof is still a stack of oversized intersecting flat hip slabs swallowing pavilion relief, tower is a plain pyramid cap with sparse openings vs the ornate tower in photos, and west entry porch/steps are not legible in render. Fixes: Break main hip into coherent pavilion roofs at lower pitch with clear junctions, add tower arched openings/bracketed stage detail, make west entry/steps legible; re-render from west/south photo viewpoints. Regression/detail: Improved openings/features (+1.0/+0.5, regular tall sash, spire silhouette); massing unchanged due roof-slab stacking. No bowtie/X regression. Evidence: nomination Text+Photos from iowa nps-cache, prior JUDGE.md, stage-5 render.png/candidate.gltf (candidate hash = rounds/stage-5.gltf). Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge.
