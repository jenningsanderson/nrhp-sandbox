---
nrhp_ref: '82000130'
name: Bird's Nest, The
state: rhode-island
county: Newport
city: Newport
address: 526 Broadway at One Mile Corner
gers_id: e108bffe-b591-4b3e-8a9d-f15ce55f43e6
overture_version: 2
status: held
lon: -71.3019162
lat: 41.5057027
eave_height_m: 5.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000130
sculpt: sculpt.py
anchor:
  lon: -71.3019162
  lat: 41.5057027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002300ee6852d351c07bd7a02fbdc04440f991110654d351c02308a1cdbbc04440d690b8c752d351c03c28cd8bb8c0444000ff942a51d351c095f7ccedb9c044402300ee6852d351c07bd7a02fbdc04440
  bbox:
  - -71.3020034
  - 41.5056319
  - -71.301829
  - 41.5057735
publishable: false
held_reason: name/size reassignment score 30.4 dist 29.6m named Birds Nest; identity
  provisional
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: name/size reassignment score 30.4 dist 29.6m named Birds Nest; identity
    provisional
  sculptor_agent: bb6ce746-164c-435f-ad13-09af9a90c3cd
  judge_agent: 537bd097-ff0d-4c95-9a9f-4c2443c757eb
  fix_agent: 3b5b0f09-73f0-4cb2-a213-f496f4bc0617
  rejudge_agent: 5874c2d8-375c-4fc5-8ff6-3f6a8bb933ea
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000130 — Bird's Nest, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (judge fix round), `stage-7.gltf`
(re-judge fix round; candidate = stage-7, no stage-6 model -- re-judge gate).
Stage-7 = candidate, verified standalone rerun exit 0, sha256[:16] 275c422eb21cade9.
Facade render `render-facade.png` (z-buffer, Bird's Nest front) compared
with nomination photos; `render.png` is the same stage-7 facade render.
**Stage-7 fix round applied; awaiting independent re-judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Birds Nest mid-18th-century frame clapboard house: main body 2.5-story flank-gable three-by-two-bay about 27 feet square, two-story gable rear ell about 18 feet square with small back chimney, large stone/brick chimney behind main ridge; additions: vestibule, south kitchen/bath addition, two two-story semi-octagonal bay windows south and north, front porch with panelled Greek Revival piers, Gothic trefoil fret cornice, clapboard end walls with glazed lancet windows; Greek Revival raking cornices, recessed-panel corner pilasters, plain plank casings, 6/6 sash (south bay floor-length triple-hung), sidelighted Federal/Greek entrance, fieldstone foundation. Photo1 front: white clapboard, dark flank-gable roof, porch with fretwork.

## Match decision

Chosen e108bffe v2 score30.4 dist29.6m name Birds Nest area118.3m2; documented main 27ft sq + ell 18ft sq + additions ~=118m2. Rejected nearer unnamed b37aee7b/21c412da (no name, wrong plan). Name+size convergence, flagged provisional (score<34).
Chosen GERS e108bffe-b591-4b3e-8a9d-f15ce55f43e6 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.30191620, 41.50570270), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor palette in `sculpt.py`,
   panelized walls (1.1 m), openings proud; Main eave 5.6m/ridge 8.1m from 2.5-story main block text+photo; Overture h6.13 between.
5. Stage-5 judge fixes: two-storey semi-octagonal bays moved to documented south/north flanks and visible (were cylinders hidden at gable ends), floor-length triple-hung south-bay sash, panelled Greek Revival porch piers, pierced trefoil fret cornice (discs + hanging teeth), clapboard porch end walls with glazed traceried lancets, recessed-panel corner pilasters, raking cornices, fieldstone foundation tone with block coursing, fenestrated gable ends, proud 6/6 sash with glazing bars, valid clapboard texture. Identity/footprint/anchor unchanged (unsure-match retained).
7. Stage-7 re-judge fixes (candidate): modest 6/6 sash (about 0.82x1.5 m, true 2x3-per-sash muntins, mid-tone glazing material split) on every elevation (was tall black slabs; documented floor-length south-bay triple-hung retained); single sidelighted entrance door; corner pilasters and raking cornices legible (wider/prouder trim, recessed panel tone, capital/base blocks, double raking strip); mortared fieldstone foundation in varied stone tones with mortar gaps on main/ell/east end (was dark brown band). Identity/footprint/anchor/GERS unchanged (unsure-match retained).
Gaps/inference: unseen elevations follow documented rhythm (labelled
inference where fenestrated without photo evidence); fine ornament is
proud bands/blocks/strips at signature scale. Held, publishable false,
awaiting independent re-judge.

## Judge reviews

# JUDGE — 82000130 Bird's Nest (Newport N8, independent judge, stage-3 gate)

Final scores: M/O/F/Mat/FP = 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Semi-octagonal bays sit at gable ends and barely read; porch fretwork is a thin rail, lancet porch-end windows missing
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Method: candidate = stage-3 (8e4c9aa2…); README + Section 7/photos read; own z-buffer renders vs photos. Judge did not sculpt this.

Identity: name+size convergence good — Overture name "Birds Nest", 118.3 m2 vs documented 27 ft-square main + 18 ft-square ell + additions; nearer unnamed footprints rejected for plan. Score 30.4 (<34), provisional retained; neighbour/successor risk low.
Massing/openings/features: flank-gable 3-bay main, rear ell, porch columns, two chimneys, regular sash present. Signature two-storey semi-octagonal bays are cylinders at the gable ends rather than south/north flanks and largely hidden; panelled piers, trefoil fret cornice, glazed lancet porch ends not legible.
Materials/footprint: explicit white clapboard/dark roof matches; fieldstone foundation only pale band. Documented-size inset justified.
Stage-5 fix list: (1) bays to documented flanks, floor-length south sash; (2) panelled piers + fret cornice + lancet ends; (3) pilasters/raking cornice; (4) stone foundation tone.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40 (massing/openings/features/materials/footprint)
Verdict: HELD
Largest discrepancy: Sash everywhere overscaled into tall black slabs dominating the elevations vs the modest 6/6 windows in the front photo
footprintProblem: unsure-match

Method: candidate = stage-5 verified sha256 1121fe848dbd747c… (identical hashes); README stage-5 notes checked against own z-buffer facade renders (az 0/90/180/270, low + elevated) vs nomination photos/text and stage-3 for regression. Judge did not sculpt or fix this.
Massing/features: stage-5 fix is real — two-storey semi-octagonal bays now sit on the documented south/north flanks and read clearly with floor-length south sash, panelled porch piers with pierced trefoil fret cornice (discs + hanging teeth) and glazed lancet porch end wall are legible, flank-gable main + rear ell + two chimneys correct; no regression vs stage-3. Corner pilasters/raking cornices remain barely legible and porch is narrower than the photo's full-front porch.
Openings/materials: proud sash with glazing bars and fenestrated gable ends, white clapboard/dark roof palette correct; but window height/width is grossly over scale on every elevation, and the foundation is a dark brown band rather than mortared fieldstone.
Identity/footprint: no new evidence; name+size convergence retained as provisional, unsure-match retained, FP capped at 3.5.

## Independent re-judge — stage-7
Re-judge scores: 3.5/4/3.5/3.5/3.5 = 3.60 (massing/openings/features/materials/footprint)
Verdict: PASS
Largest discrepancy: Mortared fieldstone foundation still reads as a plain taupe band with no visible stone variation/mortar, and the entrance porch is narrower than the photo's full-front porch
footprintProblem: unsure-match

Method: candidate = stage-7 verified sha256 275c422eb21cade9… (candidate and rounds/stage-7.gltf identical, matching README rerun claim; sculpt not rerun by judge); README stage-7 notes checked against own z-buffer facade renders (S/N/E/W low + iso SE/NW/NE/SW, cache-newport-8/rejudge-stage7) vs nomination photos/text and stage-5 for regression. Judge did not sculpt or fix this.
Massing/features: no regression — flank-gable three-bay main, rear ell, two-storey semi-octagonal bays on documented south/north flanks with floor-length triple-hung south-bay sash, panelled Greek Revival porch piers with pierced trefoil fret cornice, glazed lancet porch end wall, two chimneys; stage-7 corner pilasters (proud trim, recessed panel tone, capital/base blocks) and double-strip raking cornices are now legible on gable ends.
Openings/materials: stage-7 sash fix is real — modest 6/6 sash at documented scale with true 2x3-per-sash muntins and mid-tone glazing on every elevation (was tall black slabs), single sidelighted entrance door; white clapboard/dark roof palette correct. Ell elevations are somewhat densely fenestrated for an 18 ft-square ell, and the claimed varied-tone mortared fieldstone does not read at facade distance — foundation remains a plain band.
Identity/footprint: no new evidence; name+size convergence retained as provisional, unsure-match retained, FP capped at 3.5. Pass bar met: mean 3.60 >= 3.5, no category < 3, footprint 3.5 >= 3.
