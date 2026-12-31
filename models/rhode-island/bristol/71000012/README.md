---
nrhp_ref: '71000012'
name: Warren United Methodist Church and Parsonage
state: rhode-island
county: Bristol
city: Warren
address: 27 Church St.
gers_id: 1ebb0963-9cf6-4b4a-b4c3-02586754eeb4
overture_version: 2
status: held
lon: -71.28356515
lat: 41.7302543875
eave_height_m: 10.8
total_height_m: 39.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000012
sculpt: sculpt.py
anchor:
  lon: -71.28356515
  lat: 41.7302543875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006e9e8fd728d251c0dc792cc775dd44404a3bdadd28d251c09a00683975dd4440f38e537424d251c0b2b8ffc874dd4440ac9ad65c24d251c0ed269ded76dd4440dcf0603024d251c04a65e5f27add44406578472124d251c00814fb157cdd444094fce31824d251c085775ecf7cdd4440eba86a8228d251c0d8ffef3e7ddd44406e9e8fd728d251c0dc792cc775dd4440
  bbox:
  - -71.2837443
  - 41.7301265
  - -71.2834532
  - 41.7303847
publishable: false
held_reason: church modelled; parsonage (point-in-footprint candidate) not modelled
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: church modelled; parsonage (point-in-footprint candidate) not modelled
  sculptor_agent: 4a062716-7ab7-4081-aa81-664f57088824
  judge_agent: d784f185-f0d3-4dd3-87b9-d063ee2ef901
  fix_agent: eda886cf-b18e-4a41-bdfb-ddcec18430bc
  rejudge_agent: 26104c0d-719d-450c-9c31-a70bd8a42d4f
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000012 — Warren United Methodist Church and Parsonage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1844 long 62x78ft gable-roofed two-story church fronting south on Church St, full two-story Greek Revival portico, steeple/spire of modified Georgian elements, sanctuary projects 6ft at north end.
- Four colossal Doric columns on granite bases rise 32.5ft to architrave/dentil/frieze/cornice/pediment; panelled pilasters divide facade, 9/9 sash ground + two-story compound 9/9 above, heavy molded lintels, pattern continued on sides; flush-board front, clapboard sides; broken-scroll pediment doorway 1958.
- Steeple three square graduated stages to octagonal cupola-base and small spire with arrow weathervane, termination 130ft from ground; stage1 rusticated with triglyph openings + bell, stage2 panelled pilasters/acroteria below four black clock faces with gold numerals. Photo p.1 viewed (south front). Parsonage (second contributing building, east) not modelled.

## Match decision

Chosen 1ebb0963 score 50.5 dist 5.7m area 602m2 named 'Warren United Methodist Church' name-sim 0.65. Rejected point-in-footprint 31664055 (score 90, 133m2 east) as the parsonage/annex, not the church; rejected 064a1e24 north neighbour and 278fba57 Baptist Church. Identity: confident by name+size.
Chosen GERS 1ebb0963-9cf6-4b4a-b4c3-02586754eeb4 (Overture version 2, score 50.5,
dist 5.7m, area 602.2m2). Anchor = footprint ring vertex-mean
(-71.28356515, 41.7302543875), never the NRHP point (-71.28338349199998, 41.73037428400005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.8m/pediment 13.2m from 32.5ft columns; total 39.6m = documented 130ft spire termination; Overture height 5.89m rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-30, per JUDGE.md)

Rebuilt the south front as three bays divided by four panelled pilasters:
centre broken-scroll-pediment doorway with fanlight, one window bay each
side (9/9 ground + two-storey compound upper, also applied to side
elevations); the two extra irregular edge windows are removed. Fixed
steeple openings per stage on all four faces (stage 1 tall bell/triglyph
arches, stage 2 four black clock discs, stage 3 small arches), added
acroteria and arrow weathervane (spire shortened so termination stays at
documented 39.6 m), and removed the duplicate pyramid pediment, keeping
one clean triangular gable pediment. Added the 6 ft north sanctuary
projection with north windows, thickened portico columns (r 0.42 to 0.55)
on granite (accent) bases, and whitened trim (0.97,0.96,0.94) via
post-write material edit. Gold clock numerals remain unmodelled (plain
discs, per standing convention). Rendered and compared with ph-01.

## Judge reviews

# Judge — 71000012 Warren United Methodist Church and Parsonage (independent, did not sculpt)

Final scores: 4.0/2.5/3.0/4.0/3.5 = 3.4
Verdict: HELD
Largest discrepancy: South front is modelled as five irregular bays instead of the documented three bays divided by four pilasters.
footprintProblem: none

Pass bar: mean>=3.5, no category<3, footprint fit>=3. Render: render.png (pipeline/render_gltf_png.py on candidate.gltf); wall texture is not shown by that renderer, so materials judged from sculpt.py palette/texture + glTF materials. Evidence: nomination Section 7 + photo ph-01 (south front/steeple).

## Per-category justification
- Massing/roof 4.0: Long gable-roofed nave (model 18.8x23.1 m vs documented 62x78 ft = 18.9x23.8 m), full two-storey portico and tall graduated steeple to the documented 130 ft (39.6 m) termination give the correct landmark silhouette. North sanctuary projection (6 ft) is missing; pediment is double-built (pyramid + gable roof overlapping) and reads messy in the render.
- Openings/bays 2.5: Front has five window/door positions at irregular spacing (u -9.4,-5.2,-1.8,1.6,5.6) where Section 7 and ph-01 show four pilasters dividing the facade into three bays (centre door, one window bay each side). Side elevations have a plausible regular four bays with pilasters, but ground/upper windows are equal rectangles rather than 9/9 below and two-storey compound 9/9 above.
- Features 3.0: Four colossal Doric columns, entablature/dentil band, three graduated square steeple stages, octagonal cupola base and spire present. But steeple arch windows are all placed at one height (14.6-18.6 m) on three different stage planes, clock is a single front disc + black box instead of four black faces with gold numerals, rustication/triglyph bell openings, acroteria and arrow weathervane are missing, columns are thin for colossal Doric.
- Materials/color 4.0: White flush-board/clapboard, grey roof, black clock accent are right; trim is cream rather than white, granite column bases not differentiated.
- Footprint fit 3.5: Named church footprint (602 m2) contains nave + portico with room to spare; model does not overshoot, but the extra footprint area (sanctuary projection/annex) is unmodelled and the parsonage is correctly excluded as a separate building.

## Identity assessment
Confident by name + size: chosen footprint is named 'Warren United Methodist Church', score 50.5 at 5.7 m, and the point-in-footprint smaller building was explicitly rejected as the parsonage. No wrong-footprint concern; extent is the church only, as intended.

## Regression/detail check
Front bay rhythm is irregular/asymmetric — a detail regression against the documented regular three-bay front. Silhouette: spire (not finial/statue) correct, no chimneys/dormers invented, signage not modelled. Steeple-stage window placement is a concrete geometry bug, not a simplification.

## Fix instructions
1. Rebuild south front as three bays: four panelled pilasters, centre broken-scroll-pediment doorway, one 9/9 ground + compound two-storey window bay each side; remove the two extra edge windows.
2. Fix steeple openings per stage (bell/triglyph openings stage 1, clock faces on four sides stage 2, small openings stage 3), add weathervane, and remove the duplicate pyramid pediment keeping one clean triangular pediment.
3. Add 6 ft north sanctuary projection, thicken portico columns with granite bases, whiten trim.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 4.0/4.0/3.5/4.0/3.5 = 3.8
Verdict: PASS
Largest discrepancy: Steeple/facade ornament remains simplified — plain clock discs without gold numerals, no rustication or panelled-pilaster detail, broken-scroll doorway reduced to lintel plus two cones.
footprintProblem: none

Justification: Massing 4.0 — long gabled nave at documented 62x78 ft scale, full two-storey portico, single clean triangular pediment (duplicate pyramid removed), graduated steeple to documented 39.6 m, 6 ft north sanctuary projection added. Openings 4.0 — south front rebuilt as three regular bays divided by four pilasters (centres -7.7/-1.8/4.1), centre door with fanlight, 9/9 ground plus two-storey compound upper windows on front and sides; extra irregular edge windows removed. Features 3.5 — four thickened Doric columns (r 0.55) on granite bases, steeple openings now per stage on all four faces (bell arches/clock discs/small arches at correct heights), acroteria and arrow weathervane added. Materials 4.0 — white clapboard/flush-board, grey roof, black clock accent, trim whitened (0.97,0.96,0.94). Footprint 3.5 — named church footprint contains nave/portico/sanctuary; parsonage correctly excluded, some footprint area still unmodelled.
Prior largest discrepancy: fixed — five irregular front bays replaced by documented three-bay pilastered front, and steeple window-height bug corrected.
Regression: none vs stage-3 description; front/side bay rhythm now regular, silhouette (spire, weathervane) correct, no invented chimneys/dormers/signage. Render: render-rejudge.png from candidate.gltf (= rounds/stage-5.gltf).
