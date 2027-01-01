---
nrhp_ref: '86002277'
name: Saints Peter and Paul Roman Catholic Church
state: iowa
county: Keokuk
city: Harper
address: 30748-30832 242nd St.
gers_id: 3d61c47e-1c36-4b35-bfa2-f884cb8d42b2
status: held
held_reason: "independent re-judge stage-5 mean 3.30 below pass bar/gate; Identity strong and floating spire ring fixed (flush band, stepped buttresses, entry gablet legible), but footprint fit still fails gate: Overture footprint is truncated fragment ("
footprint_problem: too-small
lon: -92.00588061
lat: 41.30541204
eave_height_m: 7.6
total_height_m: 27.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002277.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002277.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002277
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: "independent re-judge stage-5 mean 3.30 below pass bar/gate; Identity strong and floating spire ring fixed (flush band, stepped buttresses, entry gablet legible), but footprint fit still fails gate: Overture footprint is truncated fragment ("
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31; see Re-Judge section below"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.00588061
  lat: 41.30541204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
publishable: false
---

# 86002277 - Saints Peter and Paul Roman Catholic Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **HELD** independent re-judge stage-5 complete, HELD (see Re-Judge) (render: NE (north tower front + east nave)). NPS Text+Photos cache-first in iowa nps-cache (paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1898/99 brick Gothic church, main block 42x76 ft, tower on north facade forming front entry, south apse with two one-storey sacristies symmetrically at SE/SW corners each with bay window, polygonal apse between, common-bond orange brick with darker orange upper walls, pilasters, mock cornice with denticulation, diagonal brick buttresses at tower corners, rock-faced stone foundation, stone water table, 14 nave/sanctuary windows with brick Gothic arches/cast-stone sills/stained glass, segmental-arch sacristy windows, steeply pitched grey composition-shingle gabled roof polygonal at apse, hipped low sacristy roofs, brick chimney SW apse junction, cross-gabled tower with smaller diagonal cross-gable base for octagonal grey-slate spire, white ridge coping, decorative mid band, 5 ft spire cross. Photos confirm tall spire, lancets, sacristies.

## Match decision / footprintProblem

Footprint 14.2x18.2 m, area 132 m2 vs main block alone 12.8x23.2 m (~297 m2) plus tower/apse/sacristies: ML footprint truncated. Model built to nomination dimensions centred on anchor, extending beyond footprint N-S. footprintProblem: too-small. Anchor = footprint ring vertex-mean
(-92.00588061, 41.30541204), unverified; placement never uses the
NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint/nomination-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, foundation, brackets/dentils, sign/plaque/emblem ticks.

## Palette / heights

Wall [0.62, 0.33, 0.2, 1], roof [0.38, 0.38, 0.4, 1], accent [0.3, 0.38, 0.46, 1], texture
brick. Eave 7.6 m, total 27.5 m.

## Stage 5 fix (per JUDGE.md, re-judged below)

Replaced floating spire ring (r=1.55 m) with flush octagonal band r=0.87 m at 21.85-22.18 m (cone r~0.80 m there); stepped/tapered tower corner buttresses in three lifts with trim weatherings; strengthened entry (2.2 m arch, projecting gablet on columns); apse corner pilasters so polygonal plan reads, sacristy bay windows now project with hipped caps. Footprint remains too-small (truncated fragment) - model NOT shrunk; coordinator to flag/rematch in index. Re-rendered NE.

## Gaps

- 1963 west basement addition omitted (minor, undocumented form); interior altars not modelled; stained-glass tracery simplified; spire cross simplified.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Stage-5 independently re-judged below: status **HELD**, scores in front matter are the re-judge scores.

## Re-Judge (independent, stage-5, 2026-12-31)

Independent re-judge (did not sculpt); render.png (stage-5) viewed against
nomination evidence in this README/JUDGE.md. Pass = mean >= 3.5, no category
< 3, footprint fit >= 3; identity gates hold. No sculpt/index/JUDGE edits.

| Category | Score |
|---|---|
| Massing/roof | 4.0 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **3.30** |

Verdict: **HELD** (publishable: false, footprint_problem: too-small).

Largest discrepancy: Identity strong and floating spire ring fixed (flush band, stepped buttresses, entry gablet legible), but footprint fit still fails gate: Overture footprint is truncated fragment (132 m2 vs ~297 m2 main block alone); nomination-dimension model correctly extends beyond it. Do not shrink church to fragment.

Next fix: Coordinator flag too-small/rematch in index; no sculpt shrink. Minor: sacristy bay/apse articulation still weak from NE render.

Regression/detail: no window-overlap regression, lancets regular; spire/cross/chimney/sacristy hips correct silhouette; floating-ring defect removed.
