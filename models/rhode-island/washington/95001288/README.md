---
nrhp_ref: '95001288'
name: Westerly Downtown Historic District (Boundary Increase)
state: rhode-island
county: Washington
city: Westerly
address: Union St.
gers_id: 6160b405-0ce4-4ac4-8cb0-f04e448fc14e
overture_version: 3
status: finished
lon: -71.82988416
lat: 41.37628147
eave_height_m: 8.5
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001288
sculpt: sculpt.py
anchor:
  lon: -71.82988416
  lat: 41.37628147
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000edc506c119f551c00d141d6e2cb044402d6409c61cf551c0063708292eb04440274811be1cf551c01ea7e8482eb04440154db1b41df551c05f20add62eb044401adcd6161ef551c0efe0cc542db044401ac5cd041ef551c0f5e5bb4a2db044404f48217f1ff551c0bccb457c27b04440a32f73701ff551c0ec4fe27327b044409681b9cc1ff551c02e45a80826b0444039888cfd1bf551c0651c23d923b044408dfcb0941bf551c046cf2d7425b044400a91c2ab1bf551c0ff08c38025b044404681994a1af551c0081566eb2ab0444070d234281af551c0a9de1ad82ab04440edc506c119f551c00d141d6e2cb04440
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a7c96eb1-2558-4359-a943-8a0cdbe35fdd
  rejudge_agent: 9f09f331-2634-4496-96ec-9aabfb5bd689
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 95001288 — Westerly Downtown Historic District (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- Boundary increase adds Westerly Fire Station (1927), 7 Union St: long flat-roofed brick structure, 2 levels, 6 bays long, corner office block with hose-drying tower, first level 5 truck bays with buttressed piers, panelled wooden truck-bay doors, iron strap hinges, original metal casement sash second level, exterior light fixtures. Photo ph-1 west facade viewed. District otherwise not modelled.

## Match decision

Chosen stored candidate 6160b405 named 'Westerly Fire Department' score33.8 area641.5m2, the contributing building added by the boundary increase; top candidate 48bfbafe Westerly Transition Academy and 1461m2 fcbf086e rejected as other district buildings. Identity name-convergent, held for judge.
Chosen GERS 6160b405-0ce4-4ac4-8cb0-f04e448fc14e (Overture version 3, footprint area
650.7m2, Overture height 6.176321029663086). Anchor = footprint ring
vertex-mean (-71.82988416, 41.37628147), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 8.5m /
   total 11.0m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

five truck bays with buttressed piers, panelled doors (panel bands+strap hinges), light fixtures, second-level casements aligned over bays, corner office/hose tower raised as clear taller corner volume with louver, segmented true flat roof with parapet, dark brick base colour with light stone trim; random windows removed (none remain on west facade).
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Stage-7 fix round (2026-12-31, neither sculptor, judge, nor stage-5 fixer)

corner office/hose tower mirrored to the documented photo-left end within the same footprint (truck bays, piers, office door/window, louver with slats and sign panel mirrored with it), oversize pale cap replaced by stepped upper tower stage with thin stone coping and dark flat cap, corner piers with stone caps; truck-bay doors rebuilt as panelled wooden slabs with centre stile, panel rails, small framed door lights with dark glazing, stone lintels and strap hinges (not shattered glass). District scope/one-of-several footprint remains, so held.
Common: glazing/opening planes subdivided into <=0.28m cells and offset further proud, wall panelization finer (0.6m), roof/box planes segmented, so painter-sorted renders no longer interleave wall panels through panes as shattered triangular shards; plain dark glazing and stage-5 colours kept. Verified: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Stage-9 fix round (2026-12-31, neither sculptor, judge, nor stage-5/7 fixer)

hose-tower upper stage raised to a full level above the main roof (walls 11.6->13.4m, coping/cap to 13.7m; total_height updated) with tall legible louver in it: stone surround, dark panel, pale slats (ph-1); old low louver window removed; second-level casements narrowed (3.1->2.6m) with pale metal mullion grids proud of glazing; brick shadow courses as geometry on main block and tower (brick texture + explicit dark-red baseColorFactor kept); stone coping strip at main roof edge breaking the flat roof slab. Rejected: shrinking depth/roof -- 36x18m plan matches the name-convergent footprint and documented six bays; oversize is district scope, not the model. Mirrored tower end, panelled truck-bay doors and buttressed piers confirmed at stage-7 kept. One-of-several district scope remains, so held.
Verified: `rm candidate.gltf && uv run python sculpt.py` exit 0 from the building folder; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Judge reviews

# JUDGE — 95001288 Westerly Downtown Historic District (Boundary Increase) (independent critical judge, tranche W7)

Final scores: 2.5/1.5/1.5/1.5/3 = 2.0
Verdict: HELD
Largest discrepancy: The five first-level truck bays with buttressed piers and panelled doors — the fire station's identity in Section 7 and photo ph-1 — are entirely absent, leaving a blank long shed with four random windows.
footprintProblem: one-of-several

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 2.5 — Long 2-level flat-roofed block is hinted, but the roof renders as a sloped shed plane, the corner office/hose-drying tower is a tiny pale box at the rear corner, and height/bay rhythm (6 bays long) do not read.
- **Openings:** 1.5 — Section 7: five truck bays at first level, original metal casement sash at second level. Render shows no truck bays and four scattered square windows at wrong heights; second-level casement row absent.
- **Features:** 1.5 — Buttressed piers, panelled wooden truck-bay doors with iron strap hinges, corner office block/hose tower and exterior light fixtures are missing or token.
- **Materials:** 1.5 — Brick structure renders flat tan with a near-black roof; no brick colour/coursing, stone trim or door panelling (photo ph-1 shows dark brick with light trim bands).
- **Footprint:** 3 — README: name-convergent 'Westerly Fire Department' candidate, 650.7 m2, modelling only the contributing fire station added by the boundary increase, not the district — identity strong, scope one-of-several.

## Regression / detail pass
No over-complication; catastrophic under-modelling of the regular bay system. Random square windows replace a strict 5-bay + casement-row rhythm — regular made irregular.

## Concrete fixes
1. Cut five evenly spaced truck bays into the long facade with buttressed piers between, panelled wooden doors and strap-hinge bands; align second-level metal casements over the bays (6-bay rhythm).
2. Raise the corner office block with hose-drying tower to a clear taller corner volume at the correct end of the facade.
3. Flatten the roof to a true flat roof with parapet/cornice trim; correct eave/total heights to 2 full levels.
4. Apply dark brick with light stone trim bands/caps per photo ph-1; remove the random square windows.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.3
Verdict: HELD
Largest discrepancy: The corner office/hose tower is mirrored to the opposite end from photo ph-1 and capped by an oversize pale slab, while truck-bay doors read as shattered glass rather than panelled wood.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: long 2-level flat-roofed block, 6-bay rhythm and raised corner tower now match Section 7/photo ph-1 in kind, but roof plane reads sloped and tower placement/cap are wrong. Openings 3.5: five truck bays with second-level casements aligned over them landed and random windows are gone; door glazing/panelling is shard-like. Features 3.5: buttressed piers, panel bands/strap hinges, light fixtures and stone trim caps present, hose-tower louver token. Materials 3: dark red brick with light trim is correct in palette, without brick coursing. Footprint 3: name-convergent fire-station match, but only the boundary-increase building of the district. Regression vs stage-3: identity-defining bay system restored; tower mirroring/cap is the remaining silhouette error.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: The hose tower's upper stage is squat with its louver not legible, and only the boundary-increase fire station of the district is modelled.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-7.gltf. Massing 3.5: long 2-level flat-roofed 6-bay block with corner office/hose tower now mirrored to the documented photo-left end vs Section 7/photo ph-1; depth/roof plane remain oversize and tower cap is simplified. Openings 3.5: five truck bays with second-level casements aligned over them, office door/window and coherent glazing read; glazing shards are gone, casements are over-dark/large and door lights are crude. Features 4: buttressed piers with stone caps, panelled wooden truck-bay doors with centre stile/rails/small framed lights, stone lintels, strap hinges, sign panel and light fixtures are present. Materials 3: dark red brick with light stone trim is correct in palette, without brick coursing. Footprint 3: name-convergent Westerly Fire Department match, but one-of-several district scope. Regression vs stage-5: tower mirroring/oversize pale cap and shattered-glass doors fixed; mean remains below the pass bar.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/4/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: The raised hose tower still reads squat with a small louver against the photo's stepped tower, and only the boundary-increase fire station of the district is modelled.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-9.gltf (92e44a95). Own renders az270 (west facade/tower)/az0/az90/az180 vs photo ph-1/Section 7; model height verified 13.7 m. Massing 3.5: long 2-level flat-roofed 6-bay block, corner office/hose tower at documented photo-left end, tower upper stage raised a full level above main roof (stage-7 squat stage partly fixed) though cap remains simplified/squat vs photo. Openings 3.5: five truck bays, narrowed second-level casements with pale metal mullion grids aligned over bays, office door/window, tall louver with stone surround/dark panel/pale slats now legible but small; glazing coherent. Features 4: buttressed piers with stone caps, panelled wooden truck-bay doors with centre stile/rails/framed lights preserved, stone lintels/coping, strap hinges, sign panel, light fixtures. Materials 3.5: explicit dark-red brick (not beige) with geometric shadow courses on block and tower, light stone trim; courses regular and roof slab plain. Footprint 3: no-shrink rejection evidence-based (36x18 m plan matches name-convergent footprint and six bays; oversize is district scope), name-convergent match, one-of-several scope remains the cap. Regression vs stage-7: squat tower/illegible louver and absent brick coursing fixed; doors/piers intact, no shard glazing.
