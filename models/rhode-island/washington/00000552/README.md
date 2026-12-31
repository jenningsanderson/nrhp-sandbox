---
nrhp_ref: '00000552'
name: Tootell House
state: rhode-island
county: Washington
city: South Kingstown
address: 1747 Mooresfield Rd.
gers_id: 4fe457be-2272-4a30-ae76-a1f0d8c09c48
overture_version: 2
status: held
lon: -71.51641121
lat: 41.48141406
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000552.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000552.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000552
sculpt: sculpt.py
anchor:
  lon: -71.51641121
  lat: 41.48141406
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000ff16ae580de151c06d4ac33a9fbd4440f3f5c65a0de151c0a83462669fbd444023c21ac20ce151c0deebff779fbd4440f42675b80ce151c0cdc8c5bd9ebd4440dc57d4160de151c0d3cdb4b39ebd44405990c1e50ce151c0ab741ce49abd4440dc9f8b860ce151c03a2f04ef9abd4440a6e8ed740ce151c0db5a159799bd4440c507d1b50ae151c0bd416ac999bd444042f806150be151c0dd13da28a1bd4440b3237abe0be151c07edd8e15a1bd4440590927b30be151c0c68f8c30a0bd4440d008dbf40ce151c0c6617a0ca0bd4440b2c11d030de151c0b4942c27a1bd4440dbca01710de151c0fb5a971aa1bd44400561b8840de151c07dd756a2a2bd4440c3f5285c0fe151c0ddb17d6da2bd4440bdab1e300fe151c0cc24ea059fbd4440ff16ae580de151c06d4ac33a9fbd4440
  bbox:
  - -71.5165625
  - 41.4812497
  - -71.5162787
  - 41.4815257
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
review_status: stage-7 fix round applied after stage-5 re-judge HELD; awaiting re-judge;
  no score claimed
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ca755e02-88e1-446f-8fb6-2e58f4400580
  judge_agent: e8f5563c-5c61-4a2e-8f52-980a5b37bd45
  fix_agent: e7cf46c0-c792-431c-a10b-1330e7bd5706
  rejudge_agent: b8b28730-fc83-4666-bd09-a67993f2b0a4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000552 — Tootell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- 1932-33 Neo-Colonial, flank-gable 2.5-storey wood frame, cypress shingle walls, asphalt roof, concrete foundation, two large interior brick chimneys, large ells at south and north ends.
- West 5-bay facade: central pedimented portico, two wood columns, fanlight, leaded sidelights, 3 steps; 8/8 sash floors 1-2, 6/6 with three dormers west third storey, louvred blinds.
- East: outer bays project, one-storey narrow veranda with slate floor/square columns between them; north breezeway + attached 3-car garage (day-room). Photo 1 viewed: pale shingle, dark shutters/roof, portico.

## Match decision

Chosen 4fe457be score 14.8 dist 25.2m area 348.4m2, only candidate within 150m and size/complex-convergent (main+ells+garage); flagged assumptive. Rejected 976492c2/37311cb0/23c3b481/a319193a (154-182m) as neighbours. Identity: assumptive, provisional.
Chosen GERS 4fe457be-2272-4a30-ae76-a1f0d8c09c48 (Overture version 2, area
348.4m2). Anchor = footprint ring vertex-mean
(-71.51641121, 41.48141406), never the NRHP point
(-71.51660767699997, 41.48109297500008).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.4m from 2.5 storeys in Photo 1; Overture height 6.04m is ML mid-roof read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-31)

Independent judge HELD (see JUDGE.md); concrete fixes applied in `sculpt.py`,
candidate copied to `rounds/stage-5.gltf`, `render.png` facing the principal
facade and compared with nomination text/photos. Status remains held,
publishable false, no scores claimed.

- Split merged massing into centre main block, stepped-down south/north ells,
  projecting east outer bays, and breezeway + 3-car garage with separate roofs.
- West hero facade rebuilt legible: 5 bays, 8/8 glass sash, dark louvred
  blinds, pedimented portico (2 columns, fanlight, leaded sidelights, 3 steps),
  3 west dormers; east 8/8 windows + blinds above slate-floor veranda.
- Brick-red chimneys, cypress-shingle wall colour distinct from white trim,
  concrete foundation; explicit base colours on all materials, segmented walls.
- Deferred (not rejected): identity verification against address/aerial -
  footprint remains provisional/too-big, so status stays held.

## Stage-7 fix round (2026-12-31)

Second fix iteration after stage-5 re-judge HELD (3.20; see JUDGE.md, not
edited here). Candidate copied to `rounds/stage-7.gltf` (hash-identical),
`render.png` facing the west facade and compared with Photo 1 / Section 7.
Status remains held, publishable false, no scores claimed. Footprint, GERS
and anchor unchanged; stage-5 colours, panelization and opening offsets kept.

- Breezeway/garage subordinated and shifted north within the merged
  footprint: breezeway now v=4.7-6.0 at 2.45m (was v=0.5-4.0 at 2.8m),
  clearing the northmost west bay at v=3.5 including its louvred blinds;
  garage v=6.0-11.6, eave/ridge lowered 3.4/5.4m -> 3.0/4.7m, east face
  recessed to u=-3.2. All five west bays, portico and dormers now read.
- Identity/footprint hold unchanged and not claimed resolved: assumptive,
  provisional, too-big merged outline; status stays held.

## Judge reviews

# Judge — 00000552 Tootell House (Rhode Island, Washington County, tranche W1)

Final scores: 3/3/3/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: The merged main-house/ells/garage footprint makes one overlong blank-walled block and the defining west 5-bay portico facade does not read in the render.
footprintProblem: too-big

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-00000552.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3/5: Flank-gable 2.5-storey block, projecting east outer bays, east veranda and two large interior chimneys are present (Section 7: 'flank-gable 2-1/2-story... large ells at the south and north ends'; Photo 1). But north/south ells and breezeway/3-car garage merge into a single overlong mass; roof is one huge blank plane.
- Openings 3/5: Code places west 5-bay 8/8 sash with shutters and east windows, matching '8-over-8 in the first two stories and 6-over-6... three dormers' west. In render east wall is essentially blank behind/above veranda and west dormers/portico are not legible; louvred blinds do not read.
- Features 3/5: East one-storey veranda with square columns between projecting bays and two chimneys read well. Central pedimented portico with two wood columns, fanlight and leaded sidelights (Photo 1) is not visible/verifiable in render.
- Materials 2.5/5: Pale walls/dark asphalt roof approximate Photo 1, but cypress shingle with vertical striations, dark louvred blinds and brick chimneys collapse to flat beige/black; chimneys render near-black, not brick.
- Footprint 2.5/5: README flags assumptive/provisional identity, score 14.8 at 25.2m, 348.4m2 outline merging house, ells, breezeway/garage and veranda (too-big). Identity is provisional, not established.

## Regression / detail pass

No spire/statue-type error. Over-complication is footprint-driven: merged outline triangulates into large blank facets that swallow regular 8/8 window rhythm; veranda roof fragments into spikes. Regular facade windows must stay regular and visible.

## Concrete fixes

1. Split massing visually into main block, south/north ells and north breezeway/garage with roof breaks/step-downs inside the merged outline; do not extrude one roof over all.
2. Re-render/check west elevation: pedimented portico, 2 columns, fanlight/sidelights, 3 steps, 5 bays, 3 west dormers must read; add/raise east 8/8 windows above veranda roof with dark louvred blinds.
3. Brick-red chimneys, cypress-shingle wall tone/texture distinct from trim, slate veranda floor; verify identity against address/aerial before any PASS.

## Independent re-judge — stage-5

Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: The provisional merged footprint still drives an overlong composition in which the breezeway/garage block obscures part of the west five-bay facade.
footprintProblem: too-big

Justification: Massing 3.5: split main block, stepped ells, projecting east bays (coded) and separate breezeway/3-car garage roofs fix the stage-3 single blank extrusion, matching Section 7 'flank-gable 2-1/2-story... large ells at the south and north ends', though the whole remains overlong and the garage foreground dominates. Openings 3.5: west 8/8 sash with dark louvred blinds and three 6/6 dormers now read as in Photo 1, but one ground bay is hidden behind the breezeway and pane subdivision is schematic; east 8/8 above the veranda are coded, not visible in this render. Features 3.5: pedimented portico with two columns, sidelights and steps, east slate-floor veranda with square columns (coded) and two large chimneys are present, though fanlight/leaded glass read only as dark slabs and the portico roof is hip-like. Materials 3: brick-red chimneys and pale cypress-shingle walls distinct from trim improve on stage-3 flat beige/black, but vertical striations/angled cuts and slate are not textured. Footprint 2.5: identity remains assumptive/provisional (score 14.8, 25.2 m, 348.4 m2 merging house/ells/breezeway/garage/veranda, too-big) and was explicitly deferred, so no PASS regardless of facade gains; no new over-complication beyond the footprint-driven blank gable end.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: The provisional merged footprint still drives an overlong composition with a blank ell gable end, despite the now-clear west facade.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash verified identical to rounds/stage-7.gltf. Massing 3.5: the stage-7 fix succeeds — breezeway/garage are subordinated, lowered and shifted clear to the left in the west render, with separate roofs and stepped ells against the flank-gable 2.5-storey main block per Section 7, but the whole remains overlong and the right ell gable end is a large blank wall. Openings 3.5: all five west bays now read on both floors with dark louvred blinds and three dormers, matching Photo 1 and the documented 8/8 sash, though panes/blinds merge into dark slabs and east windows above the veranda are coded, not visible here. Features 3.5: pedimented portico with two columns, sidelights and steps, two large brick chimneys and garage doors are present, though the portico roof reads hip-like and fanlight/leaded glass are dark slabs. Materials 3: brick-red chimneys and pale cypress-shingle walls distinct from trim hold from stage-5 with no regression, but shingle striations and slate veranda floor are untextured. Footprint 2.5: identity remains assumptive/provisional (score 14.8, 25.2 m, 348.4 m2 merging house/ells/breezeway/garage/veranda, too-big) and explicitly unresolved, so no PASS regardless of the facade gain.
