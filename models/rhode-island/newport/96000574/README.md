---
nrhp_ref: '96000574'
name: Emmanuel Church
state: rhode-island
county: Newport
city: Newport
address: 42 Dearborn St.
gers_id: ef892064-b5f1-4e67-9112-cd4ad1ef1e10
overture_version: 1
status: held
lon: -71.3123702
lat: 41.4795619
eave_height_m: 14.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000574
sculpt: sculpt.py
anchor:
  lon: -71.3123702
  lat: 41.4795619
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000002b29c12cfed351c04995720866bd444035e213fc00d451c0b4d59b0766bd4440db4e5b2302d451c0b4d59b0766bd4440db4e5b2302d451c0204a0f9e64bd4440f3aace6a01d451c0204a0f9e64bd4440f3aace6a01d451c0e094038761bd444054d3e418ffd351c0e094038761bd444089737918ffd351c0589d8b7560bd4440e3930497fdd351c0589d8b7560bd4440e3930497fdd351c0accf30105fbd4440c6f0225dfdd351c0accf30105fbd4440c6f0225dfdd351c04738d2be5ebd444038b5d892fad351c04738d2be5ebd444038b5d892fad351c0f3a908dc5fbd4440fdb33055fad351c0f3a908dc5fbd4440fdb33055fad351c0331d95f661bd444032b0e99cfad351c0331d95f661bd4440fd0f559dfad351c0a222f36d66bd44402b29c12cfed351c00d631c6d66bd44402b29c12cfed351c04995720866bd4440
  bbox:
  - -71.3126305
  - 41.4794539
  - -71.3121541
  - 41.4796884
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: 5658eb37-e3d3-4b6e-8780-5568dc087885
  rejudge_agent: 9a75c63b-a502-4231-8404-d1ffc41a1706
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000574 — Emmanuel Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `cd6bfce095fad630e2e1e28619fb0641c1765a2a3c69f45888083de8850c368e`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered (cache render_mpl.py, same projection
as pipeline/render_gltf_png.py) and compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'monumental, high-shouldered granite church with thrusting corner tower and attached stucco-and-half-timber parish house... oriented east-west parallel to Dearborn Street; high-ceiling flat-roof nave with tall clerestory, low shed/flat aisles; south aisle extends south for easternmost three bays to embrace corner tower, within is chapel; four-stage battlemented tower at southeast corner; battered buttresses frame bays, clasping buttresses tower; banked lancet stained glass in Tudor-arch openings; large complex stained glass east/west; seam-face random-course ashlar Weymouth granite warm ochre, limestone trim'. Photo 1 SE corner: battlemented granite tower with paired louvered lancets, chapel lancets left.

## Match decision

Chosen named 'Emmanuel Church' ef892064 v1 score 41.7 name-sim 1.00, dist 23.3m, area 737.9m2, 40.0x25.9m complex incl. west parish house; nearer small unnamed fragments (61.9/51.5m2) rejected. Church (east portion) only modelled inset in footprint, parish house excluded, one-of-several. Margin over fragment 3.3 but name+size convergence decisive.
Chosen GERS ef892064-b5f1-4e67-9112-cd4ad1ef1e10 (Overture version 1).
Anchor = footprint ring vertex-mean (-71.31237017, 41.47956193), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Nave eave 13.5m flat roof; four-stage tower 24.0m battlements.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.2, HELD)

Nave section rebuilt: narrow high clerestory (eave 14.5 m, tall clerestory lancets with tracery bars) over low aisles instead of a short boxy flat-slab mass; stepped battered aisle buttresses, chapel bay buttresses/string course, stepped clasping tower buttresses; east/west great windows subdivided with limestone tracery bars and disc lights. One-of-several, parish house excluded.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `03747c3c63258e7877d426bd6766160c8b4a898951280e73a678e6d10ed6576a`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.1, HELD)

Aisle/tower detail: north aisle banked lancets with tracery bars, south aisle/chapel lancet bars, chapel east lancet, aisle string courses, limestone caps on every stepped battered/clasping buttress step so buttresses read, tower east/west lancets per stage and belfry louvres over the paired lancets. Great east/west window tracery complexified with diagonal limestone bars and roundels beyond the rectangular grid; clerestory tracery diagonals. Parish house excluded, one-of-several.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `758b3022c9f91af95dab5b71ccc18e9af0f56fa4cc49b4f94a611cd8b7dc57f1`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Stage-9 fix (after independent stage-7 re-judge mean 3.1, HELD)

Battlemented tower silhouette rebuilt: solid parapet slab lowered to a parapet base with limestone cornice, merlons with limestone coping on all four faces and corner piers/pinnacles. Buttress form: limestone caps shrunk to buttress width only with stepped weatherings and battered plinths on south-aisle/chapel buttresses, clasping tower buttress setbacks per stage, tower stage bands changed from pale trim to granite ledges with segmented limestone string courses clear of centre windows, so caps no longer read as limestone crosses. Nave roof: flat slab replaced by a shallow pitched slate roof (ridge 16.1 m over 14.5 m eave; nomination documents a flat/obtuse Perpendicular roof, slate) with filled gable ends, slate course-line relief, ridge cap and limestone eaves cornice; chapel flat slab given a pitched slate shed. Belfry limestone surrounds/sills south and east, north clerestory tracery bars proud. Parish house excluded, one-of-several.
Explicit documented `baseColorFactor` on every material including extra documented materials, panelized walls/roofs/gables, openings proud of walls (explicit proud boxes where segment outward flips would bury glazing), subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-9.gltf` (sha256 `376b206dbbfb9e16bea7aa430bf469697a70a2cf759f9f54db151e1a096257f4`), verified standalone from this folder (`rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`, exit 0) and by hash equality (`cmp candidate.gltf rounds/stage-9.gltf`). Facade-facing `render.png` rendered (z-buffer) and checked, with opposite/side elevations checked in scratch. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-9.**

## Stage-10 fix (after independent stage-9 re-judge mean 3.2, HELD; final round)

Paired belfry louvres added to the two blank tower faces (north v=-1 and
west u=12, pointed limestone lancet surrounds, dark glazing, eight louvre
slats and sill bands as explicit proud geometry), so all four tower faces
carry the paired louvered lancets of Photo 1; east pair respaced to the
same 2.8 m centres (was read as one wide light), lower-stage lancets and
segmented string courses added on the north/west faces. Buttresses project
properly: south-aisle and chapel buttresses deepened (1.45 m / 1.35 m base
projection) with stepped limestone weatherings, caps on buttress width and
battered plinths, clasping buttresses enlarged at all four tower corners
with setbacks, and projecting stepped buttresses added to the north aisle.
Great east/west windows: rectangular grid-and-disc bars removed, replaced
by tracery — three pointed lights with sub-mullions and sub-arch diagonals,
a single Perpendicular transom, main arch diagonals and a traceried head
(central circle with spokes plus two side circles). Dark ledge across the
clerestory base removed: aisle/chapel shed roofs made shallower and paler
(slate-a), with limestone aisle parapet, eaves coping and clerestory sill
strings in its place. Battlemented parapet and shallow pitched slate nave
roof kept. Parish house excluded, one-of-several.
Explicit documented `baseColorFactor` on every material (8/8), panelized
walls/roofs/gables, openings proud of walls (explicit proud boxes/prisms
where segment outward flips would bury glazing), subdivided glazing as
coherent grids, valid ashlar texture kind, stone-tone foundation.
Candidate = `rounds/stage-10.gltf`
(sha256 `46879da53f25963bd09bd833acd31418a465c195a26c6c8e43654ede5bf65d44`),
verified standalone from this folder (`rm candidate.gltf && ~/.local/bin/uv
run python sculpt.py`, exit 0) and by hash equality (`cmp candidate.gltf
rounds/stage-10.gltf`). Facade-facing `render.png` rendered (z-buffer) and
checked, with opposite/side elevations checked in scratch. **Sculptor only
— held, publishable false, awaiting independent re-judge; no score or
verdict claimed for stage-10.**

## Judge reviews

# Judge review — 96000574 Emmanuel Church

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/96000574.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Named 'Emmanuel Church' footprint (737.9m2, 40.0x25.9m) includes west parish house; church (east portion) only modelled inset, parish house excluded, hence one-of-several and FP capped.

footprintProblem: one-of-several

Assessment: Four-stage battlemented SE tower with paired louvered lancets and banked lancets present, matching Photo 1 in essence. Warm ochre granite plausible, limestone trim present; panelization diagonals strong; glazing proud, blue-dark, regular.

Largest discrepancy: Nave massing too short/boxy under a flat slab roof: high clerestory, low aisles, battered/clasping buttresses and chapel extension do not read; large east/west windows are single pointed panes, not complex stained-glass tracery.

Final scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.0 (mean 3.2)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Lengthen/raise nave with clerestory-over-aisle section; add buttresses and chapel bay rhythm.
- Tracery subdivision for east/west windows; reduce panelization diagonal visibility.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `03747c3c6325`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/96000574.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Narrow high clerestory with tall lancets over low aisles now reads on the fenestrated elevation, chapel/string-course and buttress blocks present, east/west windows subdivided. Parish house excluded, one-of-several.

Largest discrepancy: Aisle and tower elevations remain largely blank brown slabs; stepped battered/clasping buttresses barely read and great-window tracery is a rectangular grid with disc, not complex stained-glass tracery.

footprintProblem: one-of-several

Re-judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0 (mean 3.1)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `758b3022c9f9`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/96000574.png, compared against nomination Section 7
text and Photo 1. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material, valid ashlar texture kind, limestone trim, panelized walls,
proud glazing, church inset in footprint with parish house excluded — verified.

Assessment: Lancet tracery bars, belfry louvres and great-window subdivision
are present, and clerestory-over-aisle reads on the north elevation. But the
tower top is a blank slab with no battlemented silhouette against Photo 1,
buttress caps read as wrong horizontal limestone crosses through the tower
windows, the nave roof is a flat slab, south clerestory lancets are solid
dark panes, and great-window tracery is a rectangular grid with discs, not
complex stained glass.

Largest discrepancy: Battlemented four-stage tower silhouette and battered/clasping buttress form do not read; tower is a blank-topped slab over a flat-roofed boxy nave.

footprintProblem: one-of-several

Re-judge scores: 3.0/3.0/3.0/3.5/3.0 = 3.1

Verdict: HELD

Further iteration (stage-9): worthwhile — model-bound; battlements, true stepped buttress form and nave roof could plausibly lift massing/features, footprint fit is not below the bar.

## Independent re-judge — stage-9

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-9.gltf` (sha256 prefix `376b206dbbfb`); sculpt.py rerun standalone
no-args with `~/.local/bin/uv` in cache scratch (nested repo layout, stage-5 texture
source copied) reproduced candidate.gltf byte-identically. Own facade renders
(4 elevations + 2 iso, per-pixel z-buffer) in cache-newport-9/rejudge-stage9/96000574-z.png,
compared against nomination Section 7 text and Photo 1. Category order: massing/roof,
openings/bays, features, materials/color, footprint fit. Systemic checks: explicit
baseColorFactor on every material (8/8), valid ashlar texture kind, 0.9 m panelization,
proud dark glazing, limestone trim, stone-tone foundation — all verified.

Assessment: Stage-9 fixes partly verified: battlemented parapet with merlons, limestone
coping and corner piers now gives the tower its documented silhouette on all faces,
buttress caps are shrunk to buttress width with weatherings and no longer read as
limestone crosses, and the nave roof is a shallow pitched slate cap (ridge 16.1 m over
14.5 m eave) whose obtuse pitch does not contradict the nomination's flat-roof/obtuse
Perpendicular evidence at facade scale. Remaining faults are signature-scale: the
tower's south and west faces are blank slabs with no belfry louvres (Photo 1 shows
paired louvered lancets on the south face; model has them north/east only), battered/
clasping buttresses barely project from the aisle/chapel walls, a dark ledge band cuts
across the north clerestory base, and the great east/west windows remain a rectangular
grid with discs rather than complex stained-glass tracery. Parish house excluded.

Largest discrepancy: Blank south/west tower faces with no belfry louvres and barely-projecting buttresses — the thrusting battlemented corner tower of Photo 1 still reads as a slab from its principal corner.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.0/3.0/3.5/3.0 = 3.2

Verdict: HELD

Further iteration (stage-10): worthwhile — model-bound and improving; south/west belfry louvres, projecting stepped buttresses and great-window tracery are the last signature fixes and could plausibly lift openings/features toward the pass bar.

## Independent re-judge — stage-10

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-10.gltf` (sha256 `46879da53f25963bd09bd833acd31418a465c195a26c6c8e43654ede5bf65d44`);
sculpt.py rerun standalone no-args with `~/.local/bin/uv` in cache scratch (nested repo
layout, copied pipeline, stage-5 texture source) reproduced candidate.gltf
byte-identically. Own facade renders (4 elevations + 2 iso, per-pixel z-buffer, plus
north clerestory crop) in cache-newport-9/rejudge-stage10/96000574-z.png, compared
against nomination Section 7 text and Photo 1. Category order: massing/roof,
openings/bays, features, materials/color, footprint fit. Systemic checks: explicit
baseColorFactor on every material (8/8), valid ashlar texture kind, 0.9 m
panelization, proud coherent dark glazing, limestone trim, stone-tone foundation —
all verified.

Assessment: Stage-10 claims mostly verified: paired belfry louvres now appear on all
four tower faces (pointed surrounds with slats south/east/west, paired slatted lights
north), the east/west great windows have real Perpendicular tracery — pointed lights,
sub-mullions, a transom and circled traceried heads — instead of the rectangular
grid-and-disc, and the dark clerestory-base ledge is gone as a continuous band,
replaced by pale string courses/sill strings with only short dark aisle-roof segments
between buttress caps. But the projecting stepped buttresses still barely project in
elevation or iso: south-aisle buttresses read as thin pale vertical lines, north caps
as small blocks at the clerestory base, and the clasping tower corners do not thrust
as in Photo 1. Lower tower/chapel walls remain blank ochre slabs, the nave roof still
reads as a thick dark slab band edge-on, and the documented panelled south doors with
sculpture are absent. Parish house excluded. Final round — shipped with this honest
score, below the pass bar.

Largest discrepancy: Battered/clasping buttresses still do not project as stepped masses and the tower/nave walls read as blank slabs, against Photo 1's thrusting ashlar corner tower framed by clasping buttresses.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4

Verdict: HELD
