---
nrhp_ref: '97001326'
name: Our Lady Sorrows Catholic Church
state: wyoming
county: Sweetwater
city: Rock Springs
address: A at Broadway (116 Broadway St.)
gers_id: 58c4221c-d8a2-4631-b130-e8348f9fdfc3
status: held
lon: -109.22191385
lat: 41.58470215
eave_height_m: 7.6
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001326
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; reassigned ~210m from NRHP point, merged outline, anchor
    unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.22191385
  lat: 41.58470215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000110000006e2ea3fd344e5bc02cc4d963d8ca44404ac851ca354e5bc02db06c8bd7ca4440c1cd3d7f354e5bc0dffeb7edd6ca4440d8b04bf9354e5bc02d40db6ad6ca444080c7a64b354e5bc016325706d5ca4440152b5904354e5bc0fe4bad52d5ca4440a45b0aa3344e5bc04c31ac87d4ca44406ebe11dd334e5bc06387e75bd5ca44402d8a6885334e5bc03a22dfa5d4ca4440cf8d9f7c304e5bc0f78205e6d7ca44403425fecd304e5bc0fc6d4f90d8ca4440d0ec5ffe2f4e5bc00ebf9b6ed9ca444022a06758314e5bc036d6b441dcca4440868a1645344e5bc026a54522d9ca4440eb217596344e5bc06d510bcad9ca44409d256d4f354e5bc0d8abd914d9ca44406e2ea3fd344e5bc02cc4d963d8ca4440
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; reassigned ~210m from NRHP point, merged outline, anchor unverified
---

# 97001326 - Our Lady Sorrows Catholic Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script = stage 5 exactly, no stage
parameter). Rounds: `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials, judged HELD),
`stage-5.gltf` (judge fix round; candidate hash = stage-5 hash, verified).
`render.png` re-rendered with `pipeline/render_gltf_png.py` and visually
compared with nomination photos. No generic generator, no photo textures,
embedded FOOTPRINTS unchanged. Index/county README/JUDGE.md not touched.
Status: **HELD stage3 / stage5 PENDING-REJUDGE**.

## Judge (stage 3) and stage-5 fixes

Stage-3 mean 3.1 (3.0/3.5/3.0/3.5/2.5), verdict HELD (see JUDGE.md).
Stage-5 fixes addressing largest discrepancy: plan rebuilt to nomination 28.2x12.6 m; square 5x5 m NW tower projecting north; recessed west apse + NW shed sacristy; belfry double arches all four sides w/ centre columns+diamonds+friezes; portal archivolt layers, 4 columns, Pieta tympanum disc, lintel lettering ticks, lights, double doors; rose w/ Greek-cross tracery+saint panels; pilasters aligned between nave bays (N 4 pairs+single, S 5 pairs+single), corner/tower buttresses; apse windows on west/SW walls; chimney reduced to 0.7 m; west apse cross added; tile roof toned down, dark stained glass.

## footprintProblem / identity

wrong-shape / reassigned (unchanged): named footprint at 116 Broadway/A St ~210 m from NRHP point, outline merges nave+apse+tower+sacristy, anchor unverified -- HELD until reassignment independently verified; no new verification evidence in cache, none claimed.

## Regression / detail check (stage 5)

Openings kept regular/bay-aligned (no irregular overlapping shapes added);
silhouette details checked against nomination text/photos (signage,
chimneys, dormers -- none added without evidence; invented stage-3 details
noted in JUDGE.md removed/rescaled where flagged). Complexity added only
where judge/evidence called for it.

## Gaps / unmodelled

Stained-glass/Pieta/saint imagery, combed brick not modelled (no textures); school unmodelled; anchor unverified.

## Judge reviews

# 97001326 Our Lady Sorrows Catholic Church — Stage 3 Judge Review

Independent judge: I am not the sculptor; this is a separate critical review of the stage-3 candidate against cached nomination Section 7 and photos, README, render.png, and sculpt.py. Verified `candidate.gltf` is byte-identical to `rounds/stage-3.gltf` (md5 d9c2919665f22914b0af5cc9cba1c64a). Render triangulation/X-panel lines were not counted as geometry.

## Evidence summary
Section 7/photos: 1932 buff combed-brick Romanesque church, red/brown clay tile roof, about 92'6" x 41'3", east gable facade to A St with archivolted four-column terra-cotta portal/Pieta tympanum/'Mater Dolorosa', rose window with Greek cross and saint panels, triple round-headed windows flanking, Greek cross at the gable peak; square three-storey NW tower with double-arched belfry on all four sides, tile gable roof and cross; paired round-arched nave stained glass between pilasters/buttresses (north four pairs plus single, south five pairs plus SE single); recessed west apse, shed-roof sacristy NW, chimney at apse/transept corner. Adjacent Catholic school in the distant photo is not the church.

Identity flag: reassigned
footprintProblem: wrong-shape

The chosen Overture-named footprint at A/Broadway has name/address/dimension convergence, but it is a reassignment about 210 m from the NRHP point, its 414 m2 outline merges nave+apse+tower+sacristy, tower depth is merged into the nave wall, and the anchor is unverified. A reassigned identity must not be passed on component appearance.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.1 < 3.5 and footprint 2.5 < 3 (no other category < 3). Reassigned/merged footprint independently bars a pass.

## Largest discrepancy
Identity/footprint certainty, expressed in the massing: the tower is a 4.6x6.6 m rectangle merged into the nave rather than a square three-storey NW tower, and the west end is a separate lower full-width gabled apse block plus shed block rather than a recessed apse/sacristy within the 92'6" rectangle. Until the reassignment and merged outline are independently verified and the plan is rebuilt to nomination dimensions, the otherwise recognisable church cannot pass.

## Other discrepancies
- Belfry double arches are placed on only three tower sides, without central terra-cotta columns/springers/slip sills, diamond ornament, buttress, crucifix/hood or tile frieze detail; tower door/steps/ramp treatment is minimal.
- Portal is a solid accent surround block with an arch panel; archivolt columns, Pieta tympanum, lintel lettering, panelled double doors/transom and light fixtures are absent. Rose window is a plain disc without Greek-cross tracery or saint panels.
- Nave window pairs are present in roughly correct counts but pilasters are a generic every-4 m rhythm not aligned to bays/buttresses; corbel-table frieze is a plain band, stained glass is pale blank panels.
- Chimney is an oversized 1x2 m mass rising to 11.5 m; apse triple windows are placed on a long south wall rather than the recessed SW apse wall, and west gable cross/bulkhead details are missing.
- Buff brick/red-brown tile/pale trim palette is broadly right, but roof colour is flat saturated red and combed brick, darker glazed headers, water table and foundation are barely legible.

## Fixes
1. Independently verify the reassignment (named footprint, 116 Broadway/A at Broadway, dimensions, orientation) and record anchor verification; keep reassigned/wrong-shape held status until then.
2. Rebuild plan to 28.2x12.6 m: square NW tower projecting correctly, recessed west apse, NW shed sacristy, buttresses at NE/SE and tower corner.
3. Model belfry double arches on all four sides with centre columns, portal archivolt/columns/tympanum, rose tracery/Greek cross, and both gable crosses.
4. Align pilasters/buttresses to the north four-pair-plus-single and south five-pair-plus-single bays; correct apse windows and reduce/reposition the chimney.
5. Tone tile/brick materials and add water table, corbel table and terra-cotta surrounds/sills as legible geometry.

## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. Reviewed README, stage-3 JUDGE above, stage-5 sculpt.py and render.png against the cached nomination evidence summarised above; no new NPS fetch needed. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 c4ea14ceb27354aa8fd7d5358de3451e230a02e72ffc50c354897adda4654054). Render triangulation/panel lines were not counted as geometry. The render is a south-side view, so the east portal/rose and west apse windows were assessed from sculpt.py, not from render legibility.

Identity flag: reassigned
footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.3 < 3.5 and footprint 2.5 < 3 (no other category < 3). Independently of appearance, the reassigned identity and wrong-shape merged footprint bar a pass: the named footprint at 116 Broadway/A St is about 210 m from the NRHP point, its outline merges nave+apse+tower+sacristy, and the anchor remains unverified with no new verification evidence in cache.

## Largest remaining discrepancy

Identity/footprint certainty remains the largest discrepancy, unchanged by the stage-5 appearance fixes: a recognisable church has been rebuilt to nomination dimensions on a reassigned, merged outline about 210 m from the NRHP point, with an unverified anchor. Until that reassignment is independently verified and recorded, the model must not be passed on component resemblance, however much the square tower, recessed apse and portal/belfry detail have improved.

Improved/regressed per stage-3 fix:
1. Verify reassignment/anchor — unchanged/not done: no new verification evidence in cache and none claimed in README/sculpt.py, so reassigned/wrong-shape HELD status correctly remains.
2. Plan/massing — improved: plan rebuilt to nomination 28.2x12.6 m, square 5x5 m NW tower projecting north, recessed west apse and NW shed sacristy, corner/tower buttresses; the tower still overlaps the nave wall in plan and apse+sacristy together still fill the west end, so Massing is 3.5, not higher.
3. Belfry/portal/rose/crosses — improved in sculpt.py: double arches on all four tower sides with centre columns, diamonds and friezes, archivolt layers with four columns, Pieta tympanum disc, lintel lettering ticks, lights and double doors, rose with Greek-cross tracery and saint panels, and facade/tower/west crosses; in the south render the belfry and facade detail barely read, and saint/Pieta imagery remains plain shapes.
4. Pilasters/apse windows/chimney — improved: pilasters aligned between nave bays (north four pairs plus single, south five pairs plus single), apse windows moved to the west/SW walls, chimney reduced to 0.7 m; nave openings remain mechanically regular dark panels rather than legible stained glass.
5. Materials — marginally improved, not resolved: dark stained glass and water table/corbel table/terra-cotta surrounds added, but the tile roof still reads flat saturated red-brown in the render and combed brick/darker glazed headers remain unmodelled, so Materials stays 3.5.

Regression/detail check: openings are regular and bay-aligned with no irregular overlapping shapes found; no invented signage, dormers or extra chimneys added, and the reduced chimney and crosses are evidenced details. Complexity was added where the stage-3 judge/evidence called for it; the regularised window/pilaster rhythm is a simplification, not over-complication. No other regression found in sculpt.py.

Next fixes:
1. Independently verify the reassignment (named footprint, 116 Broadway/A at Broadway, dimensions, orientation) and record anchor verification; keep reassigned/wrong-shape HELD until then, regardless of appearance scores.
2. Re-render from the nomination facade and tower viewpoints so portal, rose and four-sided belfry can be judged visually, not only from sculpt.py.
3. Tone the tile roof further, differentiate combed brick/water table/foundation, and give stained glass, Pieta and saint panels legible geometry or colour within the no-texture rule.
