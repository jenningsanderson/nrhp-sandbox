---
nrhp_ref: '81000258'
name: Monroe County Courthouse
state: iowa
county: Monroe
city: Albia
address: Main St.
gers_id: 8e76dc46-1648-43e0-8fa3-5516f2d91c1a
status: held
held_reason: "independent re-judge stage-5 mean 2.80 below pass bar/gate; Footprint fit fails gate (13.7x15.1 m/183 m2 fragment vs ~28x20 m true block; do not shrink to fragment) AND judged render.png again shows rear/side, not the claimed north photo el"
footprint_problem: too-small
lon: -92.80743767
lat: 41.02923067
eave_height_m: 11.2
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000258
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 2.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: "independent re-judge stage-5 mean 2.80 below pass bar/gate; Footprint fit fails gate (13.7x15.1 m/183 m2 fragment vs ~28x20 m true block; do not shrink to fragment) AND judged render.png again shows rear/side, not the claimed north photo el"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31; see Re-Judge section below"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.80743767
  lat: 41.02923067
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
publishable: false
---

# 81000258 - Monroe County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **HELD** independent re-judge stage-5 complete, HELD (see Re-Judge) (render: NE (north photo elevation + east)). NPS Text+Photos cache-first in iowa nps-cache (paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1902 courthouse, O.O. Smith architect, neoclassical derived with heavy rock-faced Richardsonian Romanesque stone exterior, clock tower with lowered roof (original spire lost, tower appears vestigial), large round-arched window above main entrance with modified Gibbs surround and decorative side panels with triangular lights, aluminium sash replacements, portion of arched window filled. Photo north elevation: symmetrical stone facade, central pedimented pavilion with paired columns, great arched window, entrance below, flanking window bays over raised basement, hip/flat roof, chimney, square clock tower behind pediment with paired arched openings and clock face under low gable cap.

## Match decision / footprintProblem

Footprint 13.7x15.1 m, area 183 m2 is a fragment of the courthouse roof/block (ML split); true block modelled at photo proportions (~28x20 m) centred on anchor. footprintProblem: too-small. Anchor = footprint ring vertex-mean
(-92.80743767, 41.02923067), unverified; placement never uses the
NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint/nomination-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, foundation, brackets/dentils, sign/plaque/emblem ticks.

## Palette / heights

Wall [0.58, 0.48, 0.38, 1], roof [0.34, 0.33, 0.32, 1], accent [0.24, 0.3, 0.38, 1], texture
stone. Eave 11.2 m, total 19.5 m.

## Stage 5 fix (per JUDGE.md, re-judged below)

Lightened hip roof (ridge 13.4->12.85 m, inset 5.0, longer ridge, was heavy slab); articulated raised basement (taller band + water table), deeper cornice, pavilion entablature, stronger paired columns (r=0.42), larger north clock face (2.15 m), tower corner pilasters. Footprint remains too-small fragment - model NOT shrunk; coordinator to flag/rematch in index. Re-rendered from north photo elevation so pavilion/columns/Gibbs arch/clock are legible.

## Gaps

- Exact plan dimensions not in nomination text read; side/rear elevations undocumented (regular bays inferred, labelled); interior counters/grilles/woodwork not modelled; clock face simplified.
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
| Features | 2.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.80** |

Verdict: **HELD** (publishable: false, footprint_problem: too-small).

Largest discrepancy: Footprint fit fails gate (13.7x15.1 m/183 m2 fragment vs ~28x20 m true block; do not shrink to fragment) AND judged render.png again shows rear/side, not the claimed north photo elevation: pedimented pavilion, paired columns, great Gibbs arched window and clock face are not legible/verified, hip roof still a heavy slab over boxy block.

Next fix: Coordinator flag too-small/rematch in index; re-render from north elevation and verify pavilion/columns/arch/clock before any pass claim; lighten hip roof/articulate basement-cornice further.

Regression/detail: bays regular, no overlap regression; lowered clock-tower cap (no spire) and chimney correct, but clock/lunette/triangular lights unverified from this angle.
