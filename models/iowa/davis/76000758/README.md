---
nrhp_ref: '76000758'
name: Troy Academy
state: iowa
county: Davis
city: Troy
address: Off IA 2
gers_id: eac9654a-6b49-4753-98a9-fc60ea9c6437
status: held
held_reason: "Two-storey clapboard 3x2-bay academy, gable roof, two end chimneys, imbricated gable courses, boarded window and corner boards legible; no belfry/pavilion (correct). Held on fit: academy portion only of merged outline, split estimated."
footprint_problem: too-big
lon: -92.20086067
lat: 40.74663900
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000758.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000758.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000758
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "Two-storey clapboard 3x2-bay academy, gable roof, two end chimneys, imbricated gable courses, boarded window and corner boards legible; no belfry/pavilion (correct). Held on fit: academy portion only of merged outline, split estimated."
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.20086067
  lat: 40.74663900
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000000c570740dc0c57c05d16139b8f5f44408509a359d90c57c05d16139b8f5f44408509a359d90c57c0490f43ab935f444090696d1adb0c57c0490f43ab935f444090696d1adb0c57c0eb3a5453925f44400c570740dc0c57c0eb3a5453925f44400c570740dc0c57c05d16139b8f5f4440
publishable: false
---

# 76000758 - Troy Academy

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, no stage parameter). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos/drawings where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, stage-5 fix done, pending re-judge** (stage-3 judge scores in
front matter/JUDGE.md; no re-judge scores claimed).

## Evidence (nomination Section 7 read; photos/drawings viewed)

1853; two-storey rectangular clapboard frame, 3 bays long x 2 wide, 26x42 ft, stone foundation faced with cement; two inside end brick chimneys pierce gable asphalt (formerly wood) shingle roof; decorative wood imbrication in gable ends; evenly spaced windows, new doorway added, some windows covered; belfry and two-storey entrance pavilion removed (1904 school adaptation, moved 1948 for gymnasium) - neither modelled. Photo: long side with door centre-right, boarded window, tall sash both floors, gable end right with 2+1 windows, weathered clapboard, no pavilion/belfry.

## Match decision / footprintProblem

Index GERS eac9654a assumptive nearest 13.5 m, score 26.5; outline 14.9x13.7 m / 178.8 m2 vs documented 12.8x7.9 m / ~101 m2: too-big, evidently merged with adjacent school/gymnasium mass to north-east. Modelled 12.8x7.9 m academy portion in southern part of outline; anchor full-ring vertex-mean, unverified.

footprint_problem: **too-big**

## Stages

1. Massing: 2-storey clapboard 12.8x7.9m portion of merged footprint, gable roof, 2 end chimneys, no belfry/pavilion (removed).
2. Openings/features: doors/windows/porches at nomination bay counts and photo rhythm, regular spacing.
3. Materials/refinement: foundation/beltcourse/cornice/brackets/chimneys/quoins as evidenced; palette below. Candidate was stage 3 at judge gate.
5. Judge fix (stage 5, HELD pending re-judge): unevidenced attic gable windows removed, gable imbrication strengthened to six stacked narrowing shingle courses on both ends, one south ground window shown covered/boarded per photo, corner boards added. Academy/gymnasium split within merged footprint still estimated; footprint_problem too-big unchanged.

## Palette / heights

Wall [0.78, 0.74, 0.66, 1], roof [0.36, 0.34, 0.32, 1], accent [0.2, 0.22, 0.24, 1], texture clapboard.
Eave 6.4 m, total 9.2 m (documented dimensions where given, else photo proportion).

## Gaps

- Split within merged footprint estimated; orientation from photo (long side south); covered windows shown as regular sash; imbrication token band in gables.
- Stage-5 fix done per JUDGE.md; independent re-judge still owed, status held until then (footprint problem unchanged, publishable: false).

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 4.0 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.40** |

Verdict: **HELD** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `held`, footprint_problem `too-big`, publishable:
false.

Two-storey clapboard 3x2-bay academy, gable roof, two end chimneys, imbricated gable courses, boarded window and corner boards legible; no belfry/pavilion (correct). Held on fit: academy portion only of merged outline, split estimated.
