---
nrhp_ref: '92001542'
name: Washington County Court House
state: rhode-island
county: Washington
city: South Kingstown
address: 3481 Kingstown Rd.
gers_id: 0c8350c2-24e0-44fb-8a49-ab0c9183925a
overture_version: 2
status: held
lon: -71.55590594
lat: 41.4842879
eave_height_m: 9.0
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001542
sculpt: sculpt.py
anchor:
  lon: -71.55590594
  lat: 41.4842879
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000cbd01d6995e351c0db1434d2f7bd4440325de38e92e351c0ff4c73e1f6bd4440a4607c8791e351c0014eefe2fdbd4440f66c0cf093e351c0b368f0adfebd4440b4ab90f293e351c0d710c1ddfebd4440fccd1f2e94e351c006f1811dffbd4440676a6d7594e351c0957d5704ffbd4440d2d8a89894e351c04e2db6a4febd4440f01f668a94e351c02b57d350febd4440f0085d7894e351c0a2a1da3bfebd4440cbd01d6995e351c0db1434d2f7bd4440
publishable: false
held_reason: reassigned from candidate pool at Courthouse Center exact location; cruciform
  block+tower merged outline; identity assumptive/merged, provisional
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: reassigned from candidate pool at Courthouse Center exact location;
    cruciform block+tower merged outline; identity assumptive/merged, provisional
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a7c96eb1-2558-4359-a943-8a0cdbe35fdd
  rejudge_agent: 9f09f331-2634-4496-96ec-9aabfb5bd689
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 92001542 — Washington County Court House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- 1892 cruciform-plan 2.5-story random-course rough-face granite ashlar, cross-gable roof, 4-story pyramidal-roof tower SW corner, circular conical-roof turret NW corner, dark granite watertable/stringcourses/voussoirs.
- South facade: tower bay west (inset panel, paired windows 2nd, round-arch 3rd, tripartite blind arcade 4th) + 2-bay gable east (1-story round-arch porch off-centre, 2 small 1st windows, 2 large round-arch 2nd, paired attic). West/east central gable sections 3 windows x 3 stories (rectangular/round-arch/small rectangular), chimneys between north/central bays, north barrel dormers x3, east oriel conical roof. Photo ph-1 south facade viewed; interiors not modelled.

## Match decision

Stored candidates east of NRHP point are fragments/neighbours, rejected. Chosen 0c8350c2 from overture-ri-candidates.json at Courthouse Center exact location 41.484188,-71.555902, area363.6m2 bbox20x28m h7.9m: cruciform block+tower merged outline. Identity assumptive/merged, held.
Chosen GERS 0c8350c2-24e0-44fb-8a49-ab0c9183925a (Overture version 2, footprint area
363.6m2, Overture height 7.903295993804932). Anchor = footprint ring
vertex-mean (-71.55590594, 41.4842879), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 9.0m /
   total 16.5m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

south tower bay explicit (inset panel, paired 2nd, round-arch 3rd, tripartite blind arcade in pale infill 4th), east gable round-arch porch with side arches, west/east central 3x3 grids, north dormers x3 (gabled approximation of barrel dormers), tower slimmed/raised to 4 stories, granite ashlar base colour with darker stringcourses, slate roof.
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Stage-7 fix round (2026-12-31, neither sculptor, judge, nor stage-5 fixer)

cross-gable roof cleaned into a hierarchy: main south gable primary (ridge 12.8m), cross arm subordinate (ridge 12.6->11.0m), segmented clean roof planes, no tangled pyramid; tower slimmed 4.6->3.8m and raised (walls to 14.6m, pyramidal roof to 18.4m) with paired/round-arch/blind-arcade windows refitted, pale inset panel with frame replacing the dark inset square, corner pinnacles. Merged footprint remains, so held.
Common: glazing/opening planes subdivided into <=0.28m cells and offset further proud, wall panelization finer (0.6m), roof/box planes segmented, so painter-sorted renders no longer interleave wall panels through panes as shattered triangular shards; plain dark glazing and stage-5 colours kept. Verified: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Stage-9 fix round (2026-12-31, neither sculptor, judge, nor stage-5/7 fixer)

cross-arm end walls fenestrated (east/west elevations per Section 7: paired round-arch 2nd, small 1st, attic window in gable) -- east wall was blank; roof planes segmented finer (0.75m/4 rows) so cross-gable valleys sort locally over the east slope; random-course ashlar coursing as geometry on main block, cross arm and tower (dark granite lines behind opening trim; stringcourses/watertable kept, ashlar texture + explicit granite baseColorFactor); barrel-vault dormers (arc-segmented barrel roofs, arch windows, closed fronts) replacing gable-dormer approximations at the same north positions (Section 7: three barrel dormers; placement not photo-verifiable, only facade photo exists); sloped segmented porch roof with fascia replacing flat slab; oriel windows + corbel. Tower, blind arcade and porch confirmed at stage-7 kept. Merged footprint remains, so held.
Verified: `rm candidate.gltf && uv run python sculpt.py` exit 0 from the building folder; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Judge reviews

# JUDGE — 92001542 Washington County Court House (independent critical judge, tranche W7)

Final scores: 3.5/2.5/3.5/2.5/3 = 3.0
Verdict: HELD
Largest discrepancy: The south facade's tower bay (paired/round-arch windows and tripartite blind arcade) and two-bay gable with round-arch porch do not read — openings are sparse slits on blank granite-tan walls.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 3.5 — Cruciform cross-gable block, 4-story pyramidal-roof SW tower, conical turret/oriel and 1-story porch match Section 7/photo ph-1 south facade; tower is too squat and roof planes tangle at the crossing.
- **Openings:** 2.5 — Section 7: tower inset panel, paired 2nd, round-arch 3rd, tripartite blind arcade 4th; east gable 2 small 1st + 2 large round-arch 2nd + paired attic; west/east central sections 3 windows x 3 stories. Render shows a few arched slits and a dark square on the tower; regular grids and arcade are missing.
- **Features:** 3.5 — Tower, turret, oriel with conical roof, porch, chimneys and dark stringcourses/watertable are present; barrel dormers (north x3) and blind arcade absent, porch roof is a flat slab.
- **Materials:** 2.5 — Random-course rough-face granite ashlar with darker granite trim and slate roof renders flat tan with dark bands; closer than others due to trim, but no ashlar coursing.
- **Footprint:** 3 — README: rematch at Courthouse Center exact location, identity assumptive/merged; 363.6 m2 bbox 20x28 m merging cruciform block+tower — plausible size, outline merged.

## Regression / detail pass
Tower/turret silhouette is correct in kind (pyramidal tower vs conical turret distinguished), but window shards and the dark tower square are detail errors; regular 3x3 central grids were made irregular/sparse.

## Concrete fixes
1. Build the south facade explicitly: tower bay with inset panel, paired 2nd, round-arch 3rd and tripartite blind arcade 4th; east gable with round-arch porch, 2 small 1st, 2 large round-arch 2nd and paired attic windows.
2. Lay out west/east central 3x3 window grids (rectangular/round-arch/small rectangular by story) and north barrel dormers x3.
3. Raise/slim the tower to a clear 4-story pyramidal-roof form, clean cross-gable intersections, and give the porch a proper round-arch opening.
4. Add granite ashlar coursing with darker watertable/stringcourses/voussoirs; keep slate-tone roof.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.2
Verdict: HELD
Largest discrepancy: The cross-gable roof mass is an oversize tangled pyramid and the 4-story tower remains squat, despite the corrected south tower bay.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: cruciform block, SW pyramidal tower, conical turret/oriel and porch match Section 7/photo ph-1 in kind, but roof bulk and squat tower distort proportions. Openings 3.5: tower bay now shows tripartite blind arcade, round-arch and paired windows, east gable round-arch porch/windows and central grids are attempted; a dark inset square at tower base and shard glazing remain. Features 3.5: blind arcade in pale infill, porch side arches, stringcourses and dormers landed, barrel dormers only approximated. Materials 3: granite ashlar tone, darker trim and slate roof read, without ashlar coursing. Footprint 3: exact-location rematch is plausible but merged cruciform+tower outline. Regression vs stage-3: south facade identity fixed; roof/tower proportion is now the limiting error.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.3
Verdict: HELD
Largest discrepancy: The cross-gable roof still reads as large overlapping planes over a blank east wall, despite the corrected tower.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-7.gltf. Massing 3.5: cruciform block with slimmed, raised 4-story pyramidal-roof SW tower, conical turret/oriel and porch match Section 7/photo ph-1 in kind and the cross arm is subordinate, but roof planes still tangle at the crossing/east slope. Openings 3.5: tower inset panel, paired 2nd, round-arch 3rd and tripartite blind arcade 4th read, with east-gable round-arch porch/windows; glazing shards are gone, central grids remain sparse. Features 3.5: blind arcade, porch, stringcourses/watertable, pinnacles and dormer approximations present; barrel dormers and porch roof remain simplified. Materials 3: granite tone, darker trim and slate roof read, without ashlar coursing. Footprint 3: exact-location rematch plausible but merged cruciform+tower outline, identity assumptive. Regression vs stage-5: squat tower/dark inset square fixed and roof hierarchy improved; roof-plane overlap persists.

## Independent re-judge — stage-9
Re-judge scores: 3.5/4/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: Cross-gable roof planes still tangle at the crossing and the oriel reads as a blank cylinder, despite the fenestrated cross-arm ends.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-9.gltf (024d339c). Own renders az0 (south)/az90+az270 (east/west cross-arm ends)/az180 (north) vs photo ph-1/Section 7. Massing 3.5: cruciform block, slim raised 4-story pyramidal SW tower, conical NW turret, subordinate cross arm; finer roof segmentation improves the east slope, crossing still tangled. Openings 4: stage-7 blank east wall fixed — east/west cross-arm ends now fenestrated per Section 7 (paired round-arch 2nd, small 1st, attic gable window), tower inset/paired/round-arch/blind-arcade sequence and south porch/windows read, no shards. Features 3.5: blind arcade, sloped porch roof with fascia, stringcourses/watertable, pinnacles, oriel windows/corbel; barrel-vault dormers replace gable approximations at the documented three north positions (az180, arched fronts legible) but placement is not photo-verifiable — only the facade photo exists — and oriel body is blank. Materials 3.5: explicit granite tone (not beige), darker trim, slate roof, geometric random-course ashlar lines on main/cross-arm/tower; courses regular-horizontal rather than random. Footprint 3: exact-location rematch plausible, merged cruciform+tower outline remains the cap. Regression vs stage-7: blank east wall, flat porch slab and absent coursing fixed; tower/arcade preserved, no complexity without evidence beyond labelled dormer placement.
