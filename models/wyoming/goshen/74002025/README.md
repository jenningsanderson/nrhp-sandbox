---
nrhp_ref: '74002025'
name: South Torrington Union Pacific Depot
state: wyoming
county: Goshen
city: Torrington
address: U.S. 85
gers_id: f29ecd03-ab93-4c8d-a39a-0919c99c1757
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; footprint wrong/provisional: GERS is Homesteaders Museum grounds,
  not depot footprint; model placed from NRHP point + documented plan'
lon: -104.183819
lat: 42.04744651666667
eave_height_m: 3.9
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002025
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; footprint wrong/provisional: GERS is Homesteaders
    Museum grounds, not depot footprint; model placed from NRHP point + documented
    plan'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.183819
  lat: 42.04744651666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000070000009c8136dec20b5ac062c5049035064540a6be87a6c70b5ac01442621635064540c5f70f33c50b5ac0efcb99ed0a06454078a51b17c40b5ac0da4246f6f705454008aef204c20b5ac06326512ff8054540b587bd50c00b5ac0c5f0c7a30a0645409c8136dec20b5ac062c5049035064540
  bbox:
  - -104.1840607
  - 42.0466297
  - -104.183613
  - 42.0485096
publishable: false
---

# 74002025 - South Torrington Union Pacific Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with nomination photos. No generic generator, no photo textures, no Mapillary needed. Index/county README/queue are the coordinator's; not touched. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos. Section 7: Spanish Mission passenger/freight depot (1926, Gilbert Stanley Underwood), N-S axis, documented 115 ft long x 23 ft wide (35.1x7.0 m); north/south ends one story, south-central two stories (agent quarters); reinforced concrete, red-brick trim/quoins, colored-slate roof; bay window mid-west (main) face; Greek-reminiscent door framing with Union Pacific plaque; ~100 ft elevated wooden loading dock at north end; tracks/brickyard west, U.S. 85 west. Photos: steep slate gable, west dormers on 2-story section, brick base, chimneys, pedimented entry.

## Match decision / footprintProblem

Top candidate `f29ecd03` named 'Homesteaders Museum' — the depot's current use (museum housed in the depot; NRHP point 4.7 m from polygon) — identity accepted, but its 4,637 m2 / ~208 m outline is the museum **grounds**, not the building footprint: **footprintProblem** for coordinator index rule. Adjacent candidates `a7b15df5` (35x11.6 m E-W) and `e910b732` (31x35 m) rejected: wrong axis/size, other museum buildings. Model built at documented 115x23 ft centred on NRHP point, offset +72.5 m u / -12.8 m v from grounds-polygon vertex-mean anchor. Identity confidence high; footprint fit poor by geometry (grounds polygon), placement rests on NRHP point + documented size/axis. Anchor unverified.

## Stages

1. Massing: one-story ends + two-story south-central block, steep slate gables, chimneys, north loading dock.
2. Openings/features: pedimented west entry+plaque entablature, bay window, west/east/end windows, freight doors, west dormers.
3. Materials/refinement: red-brick base/quoins/belt course, eave trim. Render viewed (east three-quarter): two-story centre, dormers, dock read correctly.

## Palette / heights

Tan concrete/stucco, red-brick trim/base, gray-green slate roof. One-story eave 3.9 m/ridge 6.4 m, two-story eave 6.1 m/ridge 8.8 m — photo proportions; plan documented. PENDING-JUDGE, not self-judged.

5. Stage-5 fix round (2026-12-30, addressing independent judge HELD 2.80): **footprintProblem re-checked against wyoming-matches.json candidates — no defensible depot footprint exists**: f29ecd03 is the 4,637 m2 Homesteaders Museum grounds polygon (~208 m N-S strip), a7b15df5 is a 413 m2 E-W building (~35x12 m, wrong axis) east of the NRHP point, e910b732 is a 1,091 m2 near-square building east of the point, remaining candidates are small and 235+ m south; none is the documented 115x23 ft (35.1x7.0 m) N-S depot. Model therefore kept at documented plan centred on NRHP point, offset from grounds-polygon anchor, footprintProblem documented here/in sculpt.py/glTF extras; coordinator index should record grounds polygon rejected as building footprint (index not touched in this fix round). North dock rebuilt as open elevated wooden platform ~30 m (100 ft) on paired posts with cross beams, thin deck, no solid sides (was 14 m solid slab). West dormers reduced 3 -> 2 as visible in west photo. Quoins narrowed and limited to corners, brick accent/base softened. Regression check: openings regular; render triangulation shading is artifact, not geometry. Status: **pending-rejudge**.

## Judge reviews

# Independent judge review — 74002025 South Torrington Union Pacific Depot

- **Agent role: independent judge** (not the sculptor; separate critical pass per repo `SKILL.md` judge loop, stage-3 candidate scored unchanged).
- Date: 2026-12-30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
- Evidence: Nomination Text Section 7 (Physical Appearance) read; Photos viewed (west main face with pedimented entry, bay window, dormers, quoins; SW corner with switch engine). Render.png viewed (east three-quarter).

## Scores

| Category | Score |
|---|---|
| Massing / roof | 3.5 / 5 |
| Openings / bays | 3 / 5 |
| Features | 3 / 5 |
| Materials / color | 3 / 5 |
| Footprint fit | 1.5 / 5 |
| **Mean** | **2.80 / 5** |

**Verdict: HELD** (mean 2.80; does not meet the pass bar above). Model ships with quality noted either way; below-bar triggers a fix round + independent re-judge.

## Identity check (separate from geometry)

Building identity CONFIRMED, footprint identity WRONG — flag separately: the depot (now Homesteaders Museum) is this building and the NRHP point is 4.7 m from the polygon, but matched GERS f29ecd03 is the museum GROUNDS polygon (4,637 m2, ~208 m), not the depot footprint. Geometry is placed from the NRHP point + documented 115 x 23 ft plan, offset +72.5/-12.8 m from the grounds-polygon anchor. This is a footprintProblem, not a wrong-building match.

## Largest discrepancy

Footprint fit: the model is not rooted in a building footprint at all — the matched polygon is the museum grounds. Until a true depot footprint is matched (or the grounds polygon is explicitly rejected in the index with placement documented), footprint fit cannot reach the pass bar regardless of geometry quality. Secondary: the ~100 ft elevated wooden loading dock is modelled as a 14 m solid dark-red slab that reads as a solid block, not an open elevated platform.

## Category notes

- Massing: N-S 115 x 23 ft plan, one-story ends with south-central two-story block and steep slate gables match text/photos; two-story section length (12 m) is plausible but undocumented.
- Openings: west pedimented entry, bay window, freight doors present; east/west window counts are regular inventions (text gives room sequence, not bay counts). Three west dormers modelled vs two visible in the west photo — verify before keeping the third.
- Features: plaque entablature + pediment, bay window, chimneys present; brick quoin boxes at every section break are more regular/prominent than the random-pattern quoins described and photographed.
- Materials: tan concrete/stucco, red-brick base/trim, gray-green slate is correct in hue; base band + dock slab are too dark/saturated.

## Regression / detail check

Window/opening geometry is regular rectangles with a consistent bay rhythm in every elevation — no irregular overlapping windows and no complexity added without evidence in the openings themselves. The white X/triangle shading inside windows and the diagonal seams on flat roofs in `render.png` are panelization/render triangulation artifacts, verified against GLTF vertex heights, not geometry regressions. Silhouette details (pediments, dormers, chimneys, awnings, plaques, eagle/quoins where present) were checked individually against the nomination text and photos; discrepancies are named above rather than smoothed over.

## Specific fix instructions for the next round

1. Coordinator/index: reject or replace the grounds polygon as the building footprint (rematch to a true depot outline in latest Overture, or record footprintProblem with NRHP-point placement explicitly); re-anchor the model to the building, not the grounds vertex-mean.
2. Rebuild the north dock as an open elevated wooden platform ~30 m long on posts; verify dormer count (2 vs 3) against photos; soften quoin regularity/darkness.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), 2026-12-30. Evidence re-checked: nomination Section 7 (or substitute/no-digitized status where applicable), cached photos, render.png, and sculpt.py geometry where render triangulation/painter artifacts were in question. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
| Massing / roof | 3.5 |
| Openings / bays | 3 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 1.5 |
| Mean | 3.00 |

Verdict: HELD

## Largest remaining discrepancy

Footprint fit still blocks any pass, unchanged by the fix: matched GERS f29ecd03 is the 4,637 m2 Homesteaders Museum grounds polygon (~208 m), not a depot footprint, and the stage-5 re-check correctly found no defensible depot outline among the candidates, so the model remains placed from the NRHP point at the documented 115 x 23 ft plan, offset from the grounds-polygon anchor. That documentation is honest, but it is not a footprint rooting. Secondary: the rebuilt ~30 m open dock on paired posts is correct in sculpt.py, yet its dark red-brown deck (accent material, 5.2 m wide) still reads as a solid slab from above, and east/west window counts remain regular inventions beyond the room sequence in Section 7. Two west dormers (was three) now match the west photo.

Identity flag: building identity CONFIRMED, footprint identity WRONG — depot/Homesteaders Museum is this building, but the matched polygon is the museum grounds; footprintProblem must be recorded as grounds polygon rejected as building footprint. Anchor unverified.

Fix round vs round 1: IMPROVED (2.80 -> 3.00) on dock, dormer count and quoins, no regression — but footprint fit is unchanged at 1.5, so the verdict cannot change until a true footprint is matched or the index formally records the rejection/placement.
