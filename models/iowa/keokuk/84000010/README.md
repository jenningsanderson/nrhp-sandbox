---
nrhp_ref: '84000010'
name: Lancaster School
state: iowa
county: Keokuk
city: Sigourney
address: SE of Sigourney (Lancaster)
gers_id: 545c89c4-546e-49af-b90e-d2b32d69cfa9
status: finished
held_reason: null
footprint_problem: too-big
lon: -92.16730650
lat: 41.27516150
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000010
quality:
  verdict: PASS
  mean: 3.70
  scores: {massing_roof: 4.0, openings_bays: 4.0, features: 3.5, materials_color: 4.0, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.16730650
  lat: 41.27516150
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
publishable: true
---

# 84000010 - Lancaster School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **HELD** pending independent
judge. NPS Text+Photos cache-first in iowa nps-cache (paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1881 two-storey frame school, rectangular 36x22 ft, heavy timber, clapboard, stone foundation, primary facade south: pedimented entry (originally double door, now single with sidelight infill), two 4/4 sash second-floor windows above entrance, corner boards, window surrounds with projecting sill/lintel, broad plain frieze, side walls four 4/4 sash vertically aligned, rear wall blank, open gabled belfry with square corner posts/elaborate eaves/plain cornice/vaulted ceiling above bell, brick chimney with corbelled cap at ridge north end, oval Iowa Standard School plaque above entrance. Photos: white clapboard, steep gable, belfry at south ridge, blank north gable.

## Match decision / footprintProblem

Footprint 12.5x7.4 m N-S vs nomination 11.0x6.7 m (36x22 ft): same orientation/identity, ~14% oversize each way (ML eaves), area +28%. footprintProblem: too-big. Model built to footprint bbox. Anchor = footprint ring vertex-mean
(-92.16730650, 41.27516150), unverified; placement never uses the
NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint/nomination-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, foundation, brackets/dentils, sign/plaque/emblem ticks.

## Palette / heights

Wall [0.88, 0.85, 0.78, 1], roof [0.36, 0.34, 0.32, 1], accent [0.22, 0.28, 0.34, 1], texture
clapboard. Eave 7.0 m, total 11.4 m.

## Gaps

- Interior classrooms/stair not modelled; belfry vaulted ceiling simplified; plaque as small oval tick only.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Independent judge not yet run: status remains **HELD**, no scores claimed.
