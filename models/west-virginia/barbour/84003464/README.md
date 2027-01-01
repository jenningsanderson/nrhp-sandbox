---
nrhp_ref: '84003464'
name: Peck-Crim-Chesser House
state: west-virginia
county: barbour
city: Philippi
address: 14 N. Walnut St.
gers_id: 551df5fd-1a74-4be0-a0d8-c6f9bed145ab
overture_version: 2
status: finished
held_reason: null
lon: -80.03898538888888
lat: 39.15320372222222
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003464
anchor:
  lon: -80.03898538888888
  lat: 39.15320372222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000e9eedf617f0254c0d38b35b79d934340d0d4eb16810254c028deb7109a9343401e19abcd7f0254c02f17f19d98934340b33742507f0254c03a9160aa99934340363003df7e0254c07090b52b99934340efdf617f7e0254c0b76a8df799934340609b43087e0254c0b1ad557199934340e9c605b17d0254c0c3d08f2b9a934340e3d81fcd7d0254c0e0fda7d19a93434031a479b67d0254c093bc84549b93434007567a127d0254c003ce52b29c93434037925f9a7d0254c0d301ff4a9d934340f55db6427d0254c07ae40f069e934340894567f47e0254c06d301eef9f9343408f8f71207f0254c0e41e01929f934340542f09617f0254c0793afcda9f9343409b96b3d27f0254c073f38de89e934340e27327d87f0254c014a9d5fc9d934340e9eedf617f0254c0d38b35b79d934340
  bbox:
  - -80.039129
  - 39.153095
  - -80.0388838
  - 39.1533183
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003464 — Peck-Crim-Chesser House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Victorian brick residence 1884, 2.5-story irregular plan, high pitched multiple gables with sawn bargeboards, green shingle roofs, decorative corbel-capped brick chimneys, arched attic windows with brick hoods/keystones, tall narrow sash with flat brick arches, triple bay windows segmental arches, rusticated stone sills/foundation, primary porch with ten Roman-Tuscan columns across front and part sides, parlor bay, rear porch and dependency, 1907 living-room addition. Photos: dark red brick, steep cross gables, wraparound porch, bay windows.


## Match decision

Dist 0.1 m score 39.9, 278.9 m2 irregular footprint incl. porch/addition/dependency zone; accepted, merged trace flagged.
Anchor = footprint ring vertex-mean (-80.03898538888888, 39.15320372222222),
never the NRHP point [-80.03900875299996, 39.15330834200006]. Footprint 278.9 m2,
dist 0.1 m, score 39.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 11.6 m from nomination
description + photo proportion; Overture height 4.63715124130249 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 2.90 HELD, merged footprint, pending re-judge): merged trace no longer filled -- rear dependency volume dropped from main mass and base slab shrunk to house+porch L (dependency labelled here, not modelled). Ten Roman-Tuscan porch columns wrapping front and part sides, triple bay windows (parlor hex bay + east group) with segmental arches, regular tall sash on all elevations, sawn bargeboards, arched attic window in each gable, corbel-capped chimneys. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Stage 6

Stage 6 fix (re-judge 3.40 HELD, merged footprint, pending re-judge): porch identity made legible in a front-viewpoint render -- ten Roman-Tuscan columns (8 front + 1 on each side return) enlarged, pale entablature front and returns, balustrade between front columns (gaps at centre steps and parlor bay), real side-return decks/roofs wrapping one-third of each side; parlor hex bay rebuilt in the uv frame so its triple windows sit on the actual faces (large central light + side lights, segmental-arch hood, pale dividers), east triple bay given the same hood/dividers, ridge caps separating the green roof masses. Merged trace still not filled; dependency not modelled. Rebuilt, rounds/stage-6.gltf == candidate.gltf, render.png regenerated from the front viewpoint and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 84003464 Peck-Crim-Chesser House

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-84003464.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Cross-gabled 2.5-storey brick massing and rear volume present, but gable roofs merge into one heavy green mass and porch/addition/dependency zones inflate the plan. |
| Openings/bays | 2.5 | Sparse arched windows with uneven spacing; documented tall narrow sash, triple bay windows and attic arched windows largely absent, one attic window only. |
| Features | 3.0 | Porch roof with 8 columns (documented ten Roman-Tuscan), hex parlor bay and 3 chimneys present; sawn bargeboards, bay-window segmental arches and corbel caps absent. |
| Materials/color | 3.5 | Dark red brick and green shingle roof match photos; stone foundation/sills low contrast. |
| Footprint fit | 2.5 | 278.9 m2 irregular merged trace incl. porch/addition/dependency, score 39.9; oversize base slab and volumes exceed house proper. |

Final scores: 3.0/2.5/3.0/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: The merged footprint is modelled at full extent while the identity features (ten-column wraparound porch, triple bays, bargeboard gables) are missing or token.
Specific fix instructions:
- Shrink base slab to house+porch, label/model dependency separately or drop it from main mass; do not fill merged trace.
- Restore ten porch columns wrapping front/part sides, triple bay windows with segmental arches, and regular tall sash on all elevations.
- Add sawn bargeboards, arched attic windows with hoods/keystones in each gable, corbel-capped chimneys.
- Regression/detail: window rhythm sparse/irregular; chimney silhouette present, dormers correctly absent, complexity in hex bay needs photo verification.

footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf, viewed render.png against nomination sheet, and checked sculpt.py for the ten porch columns (porch is on the far/front side in this render). Fixes largely land: dependency dropped and base slab shrunk to house+porch, regular tall arched sash on both rendered elevations, attic arched windows in gables, triple bay group and corbel-capped chimneys present, bargeboard trim follows gable slopes. Regression/detail: cross-gabled green roofs still merge into one heavy mass, porch/triple-bay identity cannot be confirmed from the render angle, and bargeboards are stepped token trim. Footprint honesty improved by not filling the merged trace, but the 278.9 m2 trace still includes addition/dependency zone and the dependency is omitted, so fit is capped.
Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: The merged footprint is no longer filled, but its extent still governs placement while the wraparound porch identity is not visible/verifiable in the render.
footprintProblem: merged

## Re-judge — stage 6 (independent, did not sculpt/fix)
Verified candidate.gltf identical to rounds/stage-6.gltf (md5 match) and viewed the front-viewpoint render.png against the cache-wv6 nomination photos and README stage-6 note. Porch identity is now legible and verifiable in the render: ten enlarged Roman-Tuscan columns (8 front + 1 on each side return), pale entablature front and returns, balustrade between front columns with gaps at steps/parlor bay, and real side-return decks/roofs wrapping one-third of each side. The parlor hex bay triple windows sit on the actual faces with segmental-arch hood and pale dividers, the east triple bay has the same treatment, and ridge caps separate the green roof masses. Regression check: regular tall arched sash, attic arched windows in the gables, stepped bargeboard trim and corbel-capped chimneys remain, dormers correctly absent, no window-rhythm regression; roofs are still heavy. Footprint honesty is maintained — the 278.9 m2 merged trace (porch/addition/dependency zone) is still not filled and the dependency is omitted/labelled rather than modelled, so fit remains capped at 3.0 despite the house+porch mass sitting correctly within it.
Final scores: 3.5/3.5/4.0/3.5/3.0 = 3.60
Verdict: PASS
Largest discrepancy: The merged footprint extent still governs placement while the dependency within it is omitted, and the green cross-gable roofs remain one heavy mass.
footprintProblem: merged
