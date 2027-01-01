---
nrhp_ref: '00000985'
name: First Methodist Episcopal Church
state: iowa
county: Worth
city: Kensett
address: 401 2nd. St.
gers_id: 99a3bf46-94b4-4793-a373-afb2e0a3c89a
status: finished
held_reason: null
footprint_problem: none
lon: -93.21142893
lat: 43.35186062
eave_height_m: 4.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000985.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000985.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000985
quality:
  verdict: PASS
  mean: 3.90
  scores: {massing_roof: 4, openings_bays: 3.5, features: 4, materials_color: 4, footprint_fit: 4}
  footprint_problem: none
  held_reason: null
  review_status: "independent judge 2026-12-31 (did not sculpt); PASS mean 3.90"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.21142893
  lat: 43.35186062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12 extract
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000b00000038e62b37874d57c0592030c50bad45405aca43f0894d57c04d1652d90bad4540bf057ef9894d57c0d25c024b09ad454031653b3a894d57c055dff94509ad45406c21c841894d57c01a715c2107ad45406798da52874d57c038b8191307ad4540617ce24a874d57c01f566e5809ad4540d3db9f8b864d57c00d198f5209ad45402cdfe984864d57c0cbdb114e0bad45406265d938874d57c048591a530bad454038e62b37874d57c0592030c50bad4540
  bbox: [-93.2115463, 43.3517784, -93.2113354, 43.3519241]
publishable: true
---

# 00000985 - First Methodist Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **finished** (independent judge 2026-12-31, mean 3.90, PASS; see JUDGE.md). Mapillary not used (nomination
text/photos sufficient, or photos not digitized and text detailed for 07000347).

## Evidence (nomination description read; photos viewed where digitized)

1899 Late Victorian/Gothic, wood frame, white horizontal drop siding, limestone foundation, asphalt roof, open eaves. Gable roof N-S, two transepts near north/back ending hip roofs, open bell tower with pyramidal hipped roof atop main gable at front (south), circular window near each gable peak, south entrance porch gabled facing 2nd St with concrete steps, east wing aux entrance + Gothic window above + 2 large Gothic east windows, west wing 2 large Gothic west + 1 north, north apse projecting with small rectangular side windows. Nave 26x40 ft, wings 11x14 / 11x18 ft, porch 5x9 ft. Photo: white church, steep gable, bell tower, Gothic side windows, south porch.

## Match decision

Top candidate kept: 1.3 m from NRHP point, cruciform outline 17.1x16.1 m matching nave+transepts+apse, N-S gable axis, south porch to 2nd St. No reassignment. **footprint_problem: none** (prose in held_reason).
Anchor = footprint ring vertex-mean (-93.21142893, 43.35186062),
unverified, never the NRHP point.

## Stages

1. Massing/roof on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch/gothic openings per evidence,
   bay rhythm regularised where elevations unphotographed.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate = stage 3; independent judge PASS mean 3.90 (JUDGE.md).

## Palette / heights

Wall [0.92, 0.9, 0.84, 1], roof [0.32, 0.3, 0.28, 1], accent [0.22, 0.3, 0.38, 1], texture wood.
Wall material carries baseColorFactor (stage-3 write) so brick/wood does not
render pale. Eave 4.6 m, total 11.5 m (documented size /
photo proportion).

## Gaps

Pending independent judge; transept/apse heights and bell-tower openness approximated from text+one photo; porch extends slightly beyond outline south.

## Independent judge (2026-12-31, did not sculpt)

Verdict **PASS**, mean 3.90 (massing/roof 4, openings/bays 3.5, features 4, materials/color 4, footprint fit 4); footprint_problem `none`. Full review in `JUDGE.md`. White wood church reads immediately: steep N-S gable, transepts with hip ends, open bell tower with pyramidal roof at front, circular gable window, gabled south entrance porch with steps, tall Gothic side windows, limestone foundation. Matches nomination text and southwest photo. Minor: bell-tower openness/apse and transept heights approximated, porch extends slightly beyond outline south — none below category bar.
