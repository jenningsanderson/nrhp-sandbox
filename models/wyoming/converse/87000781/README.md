---
nrhp_ref: '87000781'
name: US Post Office--Douglas Main
state: wyoming
county: Converse
city: Douglas
address: 129 N. Third St.
gers_id: 196a4080-52c3-4c1e-a30a-afad9ac58804
status: finished
held_reason: null
footprint_problem: none (point-in named footprint; rear wing/platform inside outline)
lon: -105.3836815
lat: 42.760641
eave_height_m: 8.3
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000781
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3836815
  lat: 42.760641
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 01030000000100000011000000d0251c7a8b585ac0c44549a35d614540b8dd150b8d585ac041c351a85d61454064dfba078d585ac0db3928bc5f61454016985f178f585ac08236dec25f6145404c38f4168f585ac0c9b4914660614540cd6960f591585ac0c3afa2506061454068452ffe91585ac0c04cca935a614540e613c31f8f585ac0c651b9895a6145405254ec1e8f585ac0baff232e5b614540e7b79ed78e585ac025404d2d5b6145407b7775d88e585ac0e3c6889f5a614540db9cef4c8d585ac06649809a5a61454047dd184c8d585ac013036e275b614540d63bdc0e8d585ac07e4397265b614540acbc2e0d8d585ac07db328475c614540c504357c8b585ac0003620425c614540d0251c7a8b585ac0c44549a35d614540
  bbox:
  - -105.3839107
  - 42.7605755
  - -105.383513
  - 42.7607518
publishable: true
---

# 87000781 - US Post Office--Douglas Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement); `candidate.gltf` equals stage 5 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared/iterated. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD at stage 3 (judge mean 3.4) / stage 5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos; Section 7 read, photos viewed (May 1984, H.J. Kolva, SE/E/NE). 1916 two-story red brick on raised basement, symmetrical five-bay west front, brick-framed semicircular arches with fan windows, flat-arched second-floor windows, copper-clad hipped roof with projecting wooden eaves, herringbone/diamond brickwork and decorative band between floors, granite entry stairs; one-story rear (east) addition c.1950 with built-up tar roof, consistent detailing.

## Match decision / footprintProblem evidence

Top candidate 196a4080 accepted: point-in-footprint, Overture name 'United States Post Office', score 103.5, 490 m2, 32.5x19.6 m envelope. West front = short face (5 bays), main block west, rear addition east inside the same outline. footprintProblem: none material; outline notches at rear addition simplified. Anchor = vertex-mean (biased north by dense north vertices), unverified.

## Stages

1 Massing: raised basement, main block, copper hip, rear addition. 2 Openings/features: arched front/side bays, entry+granite steps, second-floor sash, basement/rear windows, roof vent. 3 Materials: inter-floor band, granite water table, eave cornice, entry lanterns, tar rear roof distinguished from copper. Render (SW) viewed: 5-bay arched front and hip read correctly.

## Palette / heights

Red brick, verdigris copper hip, dark tar rear roof, granite/trim bands, dark sash. Basement 1.25 m, eave 8.3 m, ridge 10.1 m — photo-estimated.

## Gaps / unmodelled complex members

Herringbone brick pattern not modelled (band only); fan-window panel replacements not distinguished. No Mapillary needed.

## Stage 5 fix (HELD at stage 3, mean 3.4; PENDING-REJUDGE)

Judge largest discrepancy addressed: arched bays widened to 2.05 m with pale semicircular fanlights and radial division over every front/side/rear-wing arch, second-floor flat-arched windows enlarged and aligned, diamond-inset inter-floor band modelled (regular diamond row front and sides), eaves deepened (1.0 m overhang, cornice band, bracket rows) and hip steepened (ridge 10.6 m) with darker copper, rear wing detailed per Section 7 (three arched bays per facade, parapet with coping rim, inset tar roof) and the east loading platform modelled (concrete platform, brick north/east walls, overhead door, open south marquee on columns), granite stair broadened with stepped cheek walls and rails, roof vent rebuilt as a seated louvered brick block with cap, basement windows enlarged. footprintProblem: none -- point-in-footprint named match stands; FOOTPRINTS unchanged, rear wing/platform fitted to the outline's middle/east blocks. Regression/detail check: five-bay front and three-bay side rhythms regular and aligned between floors, no overlapping openings, fanlights/diamonds/brackets/lanterns checked against the 1984 photos, no dormers/signage in evidence and none added; render.png re-rendered from the southwest viewpoint and a northeast rear check view compared. Remaining gaps: herringbone brick pattern represented by the diamond band only, fan-window panel replacements not distinguished. `candidate.gltf` equals `rounds/stage-5.gltf` (hash-identical, fresh no-arg run verified).

## Judge reviews

# 87000781 US Post Office--Douglas Main — Stage 3 Judge

Independent judge (not the sculptor), critical review against cached nomination Section 7 and photos (May 1984, H.J. Kolva), README, render.png, and sculpt.py. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 3a975194266f27e6d4076154eafefc2e3b0db6677eecfbd000729bb83f929a56).

## Evidence summary
1916 two-story red brick post office on raised basement, symmetrical five-bay west front, semicircular arched first-floor bays with fan windows, flat-arched second-floor windows, copper-clad hipped roof with projecting wooden eaves, herringbone/diamond brickwork and decorative inter-floor band, granite entry stairs; one-story rear (east) addition c.1950 with built-up tar roof. Point-in-footprint, Overture-named match.

Identity flag: correct
footprintProblem: none

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 4.0 |
| Mean | 3.4 |

Verdict: HELD

Pass-bar assessment: narrowly fails — mean 3.4 < 3.5, though no category is below 3 and footprint 4.0 ≥ 3. Ship with honest quality noted; one fix round should clear the bar.

## Largest discrepancy
Openings character: the arched bays render as tall, narrow, near-black slits without fan-window division, light sash, or brick arch framing, whereas photos show broad semicircular arches with pale fanlights and multi-pane sash dominating the facade. The building is recognisable by massing, not yet by its signature fenestration.

## Other discrepancies
- Hip roof reads as a shallow green slab; projecting wooden eaves/cornice depth and roof pitch are understated, and verdigris is brighter/flatter than the dark copper in photos.
- Rear addition is a large blank-walled volume with a black tar slab; its three-bay fenestration and parapet/coping in Section 7 do not read.
- Herringbone/diamond brickwork is reduced to a plain band; granite stairs lack cheek walls/railings and are small relative to the broad photo stair.
- Roof vent/chimney block is an unexplained pale cube; basement windows are token slits.
- Brick colour in code ([0.52,0.30,0.23], brick texture) is correct in direction; pale walls in render are a texture-averaging artifact and were not scored as painted masonry.

## Fixes
1. Widen arched bays, add fanlight semicircles with radial division, lighter sash and brick arch surrounds; enlarge second-floor flat-arched windows.
2. Deepen eaves/cornice, steepen hip slightly, darken copper; detail rear addition bays, parapet and coping.
3. Broaden granite stair with cheek walls/rails, add diamond/herringbone band patterning, and correct or remove the roof vent block.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against cached Section 7/photos, README, render.png and sculpt.py. `candidate.gltf` verified hash-identical to `rounds/stage-5.gltf` (md5 6b15d8a2c294b315114706005ccdd8c7), distinct from stage 3.

Identity flag: correct
footprintProblem: none

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 4.0 |
| Mean | 3.6 |

Verdict: PASS

Pass-bar assessment: passes — mean 3.6 ≥ 3.5, no category below 3, footprint 4.0 ≥ 3. Point-in-footprint Overture-named match; no provisional/merged/complex caveat applies.

## Largest remaining discrepancy
Roof/material reading: the copper hip still reads as a broad, fairly shallow green slab in render and the pale walls understate the red brick (texture-averaging artifact; brick colour is coded), so the building is identified more by its now-correct fenestration than by roof pitch or masonry character. Herringbone brickwork remains represented only by the diamond band.

Improved vs stage 3 (3.4 → 3.6), no regression. Per-fix: arched bays widened to 2.05 m with pale fanlights/radial division — effective, signature fenestration now reads on front and sides; second-floor windows enlarged/aligned — effective; diamond-inset inter-floor band — present and regular, small at render scale; eaves deepened with cornice/brackets and hip steepened/darkened — partly effective, eave line reads, hip still slab-like; rear wing arched bays/parapet/tar roof and east loading platform — coded and partly visible, consistent with Section 7; granite stair broadened with cheek walls/rails — effective; roof vent rebuilt as louvered block — still a small pale cube in render; basement windows enlarged — present.

Regression/detail check: five-bay front and three-bay side rhythms regular and aligned between floors, no overlapping or irregular openings; silhouette checked against 1984 photos — hip, eaves, lanterns, stair and rear wing present, no dormers/signage in evidence and none added, no statue/spire-type detail error.

Next fixes: none required for the pass bar. Optional later polish: steepen/texture the copper hip, strengthen brick reading, seat/detail the roof vent, and model herringbone patterning beyond the diamond band.
