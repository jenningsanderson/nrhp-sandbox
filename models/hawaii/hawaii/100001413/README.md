---
nrhp_ref: '100001413'
name: Honoka'a United Methodist Church
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3525 Mamane St.
gers_id: 94de2938-d777-4ba6-8e1a-19416429786f
status: finished
held_reason: null
lon: -155.466484275
lat: 20.078282108333333
eave_height_m: 3.9
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001413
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
  held_reason: null
  sculptor_agent: 6c01d218-1250-4736-b9c9-7dcbe2662e3b
  judge_agent: 3e502f40-10d8-4cc6-9d80-1776b2edf474
  fix_agent: f5cee1ca-cb0e-46a5-94dd-b033e9954551
  rejudge_agent: 8cd5ae3b-63c4-4cb2-82f2-4bf7e7d13663
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.466484275
  lat: 20.078282108333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a4dbb7ffed6e63c0e6fcb90d0f1434402dd6cb4aee6e63c06f980dd70f1434401e311fb5ee6e63c0c772011e07143440da7ee838ed6e63c0a5f0452003143440ce46f828ed6e63c087472c73041434404210d6b5ec6e63c093e1783e03143440b71ecf78ec6e63c0f06140400814344069ddabfbec6e63c0f532e59e09143440f55b85deec6e63c05f8143030c14344027bd6f7ced6e63c08e2dbaab0d14344095f48b6ded6e63c0fe1076e50e1434401213d4f0ed6e63c02d61c84510143440a4dbb7ffed6e63c0e6fcb90d0f143440
  bbox:
  - -155.4666391
  - 20.0781727
  - -155.4663662
  - 20.0783733
publishable: true
---

# 100001413 - Honoka'a United Methodist Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Single-story 1927 church, stated 26x78 ft, corrugated-metal hipped roof, open eaves/exposed rafter tails, post-and-pier with vertical-slat apron, shiplap siding, Gothic + round-arched openings, square flat-roof bell tower with paired round-arch ventilators and cross near Hilo end of makai side, enclosed lanai/veranda arcade of 4 round arches on makai side, nave 23x26 ft with 3 Gothic windows/side, 30x32 ft hall, 16x23 ft library with lava-rock fireplace/chimney. Photos in Text PDF viewed (front, tower, veranda, sides, aerial, plan). Photos PDF placeholder.

## Match decision

Top-scored 43f3ce1c (195.3 m2, 4.9 m SE) REJECTED despite area near stated 26x78 ft: it is a separate building south-east of the NRHP point. Chosen 94de2938 named 'Honokaa United Methodist Church' in Overture (382.4 m2, name-sim 0.98, 30.3 m N): at -20 deg its stepped outline is orthogonal and matches nomination plan/aerial (hall block, recessed nave, makai veranda strip). Area exceeds stated 26x78 ft rectangle because plan is stepped (hall 30x32 + nave + library + veranda); flagged complex/oversize vs summary dimensions. Overture height 3.15 m is below modelled eave, treated as ML estimate.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.

## Palette / heights

Eave 3.9 m, total 7.9 m (evidence in sculpt.py/README above).

## Gaps

Complex stepped footprint modelled as hall+nave+veranda blocks; roof hips approximate aerial. Tower position from plan/photo, not footprint notch. Cross height estimated from photo.

## Stage 5 (fix round, re-judge pending)

Footprint-vs-plan reconciliation first, per the judge: the stepped
Overture outline is kept as right and the 26x78 ft summary rectangle
treated as approximate, because the nomination's own room dimensions
contradict the rectangle (the 30x32 ft hall alone is wider than 26 ft;
hall + 23x26 ft nave + 16x23 ft library + veranda cannot fit a 26x78 ft
box), and the outline traces the nomination plan/aerial (hall block,
recessed nave, makai veranda strip). The two overlapping hip roofs are
merged into one hip system: common eave line (3.7 m), common ridge
height (5.8 m) on a common ridge line, the nave/chancel hip continuing
the hall hip (text: chancel under an extension of the main roof).
Front entry moved into the vestibule under the tower, aligned with its
five steps (was displaced ~7 m onto the hall wall); the Waipio-most
veranda bay is now the open entry bay with five steps and the double
doorway into the library in its mauka wall, the other three bays
jalousie-filled. Added library 6/6 windows flanking the fireplace on
the Waipio end wall, a Gothic chancel window, conservatory sliding
windows and the five-panel door with steps at the Hilo end. Tower
shrunk to vestibule/photo proportions (2.1x3.05 m to 7.0 m) and the
cross shrunk to within the 7.9 m total height. Apron recoloured dark
green (slat gaps are below library resolution); exposed rafter tails
added under both long eaves; lava-rock chimney centred on the library
end wall in dark stone tone, truncated. Quality verdict unchanged
(HELD, re-judge pending).

## Judge reviews

# JUDGE — 100001413 Honoka'a United Methodist Church

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt); sculptor was a different agent (see README front matter).

Evidence: Nomination Text Section 7 (summary + narrative, Section 7 pp.4-7) + Photos 1-11 in Text PDF viewed (makai facade, lanai entrance, vestibule/tower, Hilo side, Waipio side/rear, cornerstone). Photos PDF is a placeholder. Render + opposite (makai/veranda) elevation viewed.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 2.5 | Text/photos: one single-story 26x78 ft building under ONE corrugated hipped roof. Model is two overlapping hip roofs (hall block 20.1x15.7 m + nave block) whose combined depth/area (~382 m2 footprint) is about double the stated 26x78 ft (188 m2); roof mass dominates and tower (3x3.1 m to 7.6 m, cross to 9.3 m vs stated total 7.9 m) is oversized vs photos. |
| Openings/bays | 3.5 | Nave 3 Gothic windows/side, 4 veranda round arches, 5 mauka clerestory hoppers, paired tower ventilators front + single sides: counts largely right. But Gothic front entry is placed on hall wall at u~6.0, ~7 m from tower, while text/Photo 4 put the double door in the vestibule under the tower (steps modelled there with no door); Waipio-most veranda bay should be open entry, not a fourth jalousie arch; library windows flanking fireplace, chancel window/door, conservatory windows missing. |
| Features | 3.0 | Tower, cross, veranda arcade, chimney, apron, steps present; cross oversized/mangled at render scale, chimney on side wall vs library Waipio end wall flanked by windows, vertical-slat apron as solid trim band, exposed rafter tails/open eaves not expressed. |
| Materials/color | 3.5 | Pale-green shiplap, light-grey totan roof, dark-green accent match colour photos well; apron/trim should be dark green, not tan trim. |
| Footprint fit | 3.0 | Blocks trace the stepped footprint outline exactly, but that footprint's area/depth contradict stated dimensions and room sizes (hall 30x32 ft, nave 23x26 ft, library 16x23 ft), suggesting merged/oversize outline; flagged complex in README, unresolved. |

Mean: 3.10 — Verdict: **HELD** (pass bar mean>=3.5, none<3, footprint>=3).

Largest discrepancy: Massing/roof: double-hip, double-area hall block vs single hipped roof over 26x78 ft building, with front entry displaced from under the tower.

Specific fix instructions:
- Reconcile footprint vs stated plan first (aerial/plan in nomination): if outline is merged, model only the 26x78 ft church under one hipped roof; if outline is right, document why and merge roofs into one hip system with correct eave line.
- Move Gothic double door into vestibule under tower aligned with steps; open the Waipio-most veranda bay; add library flanking windows, chancel/conservatory openings; shrink tower/cross to photo proportions (cross within total height); dark-green slat apron; chimney centred on library end wall.

Regression/detail pass: Window regularity: Gothic/clerestory rhythms regular, no irregular-window regression. Silhouette: cross and double-hip ridge are detail errors; overlapping hips are over-complication vs one roof.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: Section 7 (summary + narrative, pp.4-7) + Photos 1-11
in Text PDF (makai facade, lanai entrance, vestibule/tower, Hilo side,
Waipio side/rear, cornerstone; Photos PDF is a 1,965-byte placeholder).
Viewed `render.png` and opposite (makai/veranda + Waipio/library end)
elevation rendered from `candidate.gltf` (= stage-5, hash-identical);
compared with `rounds/stage-3.gltf`.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two overlapping hips merged into one hip system (common eave/ridge, chancel extension), tower shrunk to 2.1x3.05 m to 7.0 m, cross within 7.9 m total (was 9.3 m). Roof still dominates: veranda keeps a separate lower hip, and modelled depth/area remain well above the stated 26x78 ft rectangle, reconciliation argument notwithstanding. |
| Openings/bays | 4.0 | Gothic double door now in vestibule under tower aligned with steps; Waipio-most veranda bay open entry with library double doorway, other three jalousie; library 6/6 pair, chancel Gothic window, conservatory sliders, nave 3 Gothic/side, 5 clerestory hoppers. Tower ventilator pair reads as tiny marks, not Photo 4's tall round-arch pair. |
| Features | 3.5 | Tower/cross, veranda arcade, exposed rafter tails, dark-green apron, chimney centred on library end wall. Cross now undersized/dark vs prominent white cross in Photos 2/4/8; apron is solid band, not vertical slats (Photo 7); rafter tails read as small floating ticks along eaves. |
| Materials/color | 3.5 | Pale-green shiplap, light-grey totan roof, dark-green accent/apron match colour photos. Chimney modelled dark accent, not lava rock (Photo 9's prominent stone stack); koa front door not differentiated. |
| Footprint fit | 3.0 | Blocks trace stepped outline exactly; outline area (~382 m2) still contradicts stated dimensions/room sum, suggesting merged/oversize outline. Flagged, unresolved — reconciliation is plausible (30 ft hall > 26 ft width) but not proof. |

Mean: 3.50 — Verdict: **PASS** (pass bar mean>=3.5, none<3, footprint>=3),
exactly at the bar.

Largest remaining discrepancy: Footprint/roof scale — stepped outline and
single-hip roof cover far more area/depth than the 26x78 ft building and
room dimensions describe; next is cross/chimney expression (tiny dark
cross, dark chimney vs white cross and lava-rock stack in photos).

Regression/detail pass vs stage-3: No regression — Gothic/clerestory/arch
rhythms stay regular, entry/veranda-bay corrections are text/photo-based,
total height corrected 9.3 -> 7.9 m, double-hip over-complication removed.
Silhouette detail now errs small (cross) rather than oversized.
