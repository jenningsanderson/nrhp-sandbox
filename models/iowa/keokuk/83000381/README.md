---
nrhp_ref: '83000381'
name: Sigourney Public Library
state: iowa
county: Keokuk
city: Sigourney
address: 203 N. Jefferson St.
gers_id: 4743f650-e7f8-4154-941c-af7678bb447c
status: held
held_reason: "independent re-judge stage-5 mean 3.30 below pass bar/gate; South small-high window row and dark rafter tails are now legible, but the hipped roof still reads oversize/heavy with excessive overhang, swallowing the west centre pavilion: its "
footprint_problem: none
lon: -92.20365775
lat: 41.33486200
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000381
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: "independent re-judge stage-5 mean 3.30 below pass bar/gate; South small-high window row and dark rafter tails are now legible, but the hipped roof still reads oversize/heavy with excessive overhang, swallowing the west centre pavilion: its "
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31; see Re-Judge section below"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.20365775
  lat: 41.33486200
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
publishable: false
---

# 83000381 - Sigourney Public Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **HELD** independent re-judge stage-5 complete, HELD (see Re-Judge) (render: SW (west front + south, photo viewpoint)). NPS Text+Photos cache-first in iowa nps-cache (paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1912 Carnegie-type library (Patton, Holmes & Flynn): brick with stucco, stone/wood trim, hipped roof with eaves studded with bared rafters hiding window tops, centre pavilion with round-arched doorway in modified Gibbs surround and open pediment with denticular cornice, fireplace centre rear. Photo (W front & S elevations, c.1978): dark brick, raised basement with light stucco band, large multi-light west windows, row of small high south windows, basement windows/door south, chimney near ridge.

## Match decision / footprintProblem

Footprint 11.3x18.1 m N-S rectangle; west long facade to Jefferson St, centre pavilion west, south short elevation as photographed. Named OSM library footprint 47 m east is a different/newer building and was rejected. footprintProblem: none. Anchor = footprint ring vertex-mean
(-92.20365775, 41.33486200), unverified; placement never uses the
NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint/nomination-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, foundation, brackets/dentils, sign/plaque/emblem ticks.

## Palette / heights

Wall [0.42, 0.24, 0.19, 1], roof [0.32, 0.3, 0.28, 1], accent [0.2, 0.26, 0.32, 1], texture
brick. Eave 5.4 m, total 8.0 m.

## Stage 5 fix (per JUDGE.md, re-judged below)

Shrank/raised south (and north) windows to the small high row (0.55 m wide, 4.35-5.05 m, tops under eaves); replaced white bracket ticks with dark projecting rafter tails at regular 0.75 m rhythm on all eaves; enlarged west centre pavilion (to -6.7 m, 6.0 m wide, 6.1 m) with larger round-arched Gibbs doorway (2.1 m arch, Gibbs blocks flanking), bigger pediment/light; lowered hip ridge 8.0->7.75 m with longer ridge (inset 3.4) so roof reads less heavy. Re-rendered from SW photo viewpoint so pavilion/arch/pediment and south row are legible.

## Gaps

- Interior Type-I plan/fireplace not modelled; rafter tails simplified to brackets; rear (east) elevation undocumented in photo, windows inferred regular.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Stage-5 independently re-judged below: status **HELD**, scores in front matter are the re-judge scores.

## Re-Judge (independent, stage-5, 2026-12-31)

Independent re-judge (did not sculpt); render.png (stage-5) viewed against
nomination evidence in this README/JUDGE.md. Pass = mean >= 3.5, no category
< 3, footprint fit >= 3; identity gates hold. No sculpt/index/JUDGE edits.

| Category | Score |
|---|---|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.30** |

Verdict: **HELD** (publishable: false, footprint_problem: none).

Largest discrepancy: South small-high window row and dark rafter tails are now legible, but the hipped roof still reads oversize/heavy with excessive overhang, swallowing the west centre pavilion: its open pediment is a small roof bump and the round-arched Gibbs doorway reads as messy white ticks/X glazing rather than a clear Gibbs surround.

Next fix: Reduce roof overhang/pitch or raise eave-to-wall proportion per photo; rebuild pavilion as projecting volume with distinct open pediment, denticular cornice and clean Gibbs blocks; regularise west multi-light sash (no X/bowtie).

Regression/detail: south-window regression fixed and rafter rhythm improved; west glazing X/bowtie and white Gibbs ticks remain complexity without clear evidence. Silhouette chimney/hip/stucco basement correct, no dormer/spire correctly.
