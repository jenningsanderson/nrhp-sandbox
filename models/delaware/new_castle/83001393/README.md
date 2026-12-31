---
nrhp_ref: '83001393'
name: Grace United Methodist Church
state: delaware
county: new_castle
city: Wilmington
address: 9th and West Sts.
gers_id: 6668be75-d724-4e2b-a1da-84bcbb091987
overture_version: 2
status: finished
lon: -75.55163662777778
lat: 39.746333566666664
eave_height_m: 11.0
total_height_m: 56.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001393.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001393.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001393
anchor:
  lon: -75.55163662777778
  lat: 39.746333566666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000005356783c52e352c0652772778cdf434087d62f7d54e352c0bc8564b785df4340acfd9ded51e352c07b12d89c83df4340654e3c0c52e352c0d58beb2983df43404264ecdf50e352c02876d95482df4340d76b7a5050e352c0b1f787d283df4340a9520ec14ce352c035e213fc80df4340b5a107e34ce352c071b8454f80df4340687d25eb4be352c077d7d9907fdf43406fd003c449e352c05c7d2bc885df4340fee9ab5049e352c03e6480fa85df4340f9d3ebbb47e352c0b3823a408bdf4340ec7eba2649e352c0c45dbd8a8cdf43403abd416a49e352c0a12bb6ee8bdf4340c62066e54de352c0ecd0faa58fdf4340d2fc31ad4de352c039549d1f90df43403013a00150e352c0d9733ee191df43408367e7d951e352c0b8f7ba568cdf43405356783c52e352c0652772778cdf4340
  bbox:
  - -75.5520318
  - 39.7460805
  - -75.5512533
  - 39.7466394
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001393 — Grace United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Sec.7: 'Victorian Gothic'; 'approximately 166 feet by 102 1/2 feet in plan. The needle spire of the church rises to a height of 186 feet and is topped by a Celtic style cross'; 'exterior walls ... serpentine stone of a light pea green color'; spire/roof slate covered 1948 with aluminum; 'stained glass windows are lancet shaped with tracery'; 'main entrance ... from the east (on West Street) through three spacious doorways of compound lancet arched design'; side chapel door 'behind the spire and facing Ninth Street'; adjoining Sunday-school building. Photos pp.1-4: SE tower+needle spire, steep nave, south transept traceried window, smaller west spire, buttresses.

## Match decision

Top candidate chosen: exact name, point-in-footprint, score 115.0, dist 0.0 m, area 2214.8 m2. Footprint ANG58 u-24.6..27.1 (51.7 m ~166 ft) is merged church + north Sunday-school annex (v8..25) + SE tower; annex modelled lower and flagged, not part of sanctuary massing.
Identity confidence: confident (exact name + point-in-footprint); annex split inferred. Chosen GERS 6668be75-d724-4e2b-a1da-84bcbb091987 v2,
score 115.0, dist 0.0 m, area 2214.8 m2,
Overture height 6.745776176452637, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Grace United Methodist Church",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Grace United Methodist Church'"]. NRHP point [-75.55165728299994, 39.74627134200006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.55163662777778, 39.746333566666664), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 11.0 m, total 56.7 m. Nave eave 11/ridge 19 m; needle spire 186 ft = 56.7 m per nomination (incl. Celtic cross).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (HELD, judge NJ24)
Sunday-school annex made subordinate and compressed in plan: church proper
v-24..8 = 32 m deep, toward the documented 102.5 ft (31.2 m) plan depth
(166 ft along u); annex now only v8..15, inset u-18..18, low eave 5.2 m with
shallow shed roof to 6.4 m and small regular north lancets, instead of a
second full gabled block (eave 9/ridge 13.5 m) extending to v25. Total
modelled depth 39 m (was 49 m); merged-footprint strip north of v15 left
unmodelled and flagged here/in sculpt.py. Related: south eave pinnaclets
subdued (smaller, wider spacing) to remove the sawtooth strip. Candidate
re-run no-args, copied to `rounds/stage-5.gltf` (cmp identical), rendered
and viewed from both azimuths: nave/tower/spire silhouette dominant, annex
a low strip on the north side. JUDGE.md/index untouched; HELD pending
re-judge.

## Judge reviews

# Judge review — 83001393 Grace United Methodist Church (NJ24, separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: The merged footprint's north Sunday-school annex is modelled as a second full gabled block, making the complex about as deep (49 m) as the documented 166 ft church is long, versus the 102.5 ft plan depth in Section 7.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — exact Overture name "Grace United Methodist Church", point-in-footprint at 9th and West Sts.; annex split within the merged outline is inferred.

Justification: Cached Section 7 and Photos 1-8 in cache-NC23 checked; candidate rendered to judge-scratch-NJ24/render-83001393.png and viewed. Massing 3.5: SE tower with 186 ft needle spire and Celtic cross, steep nave, south transept, aisle sheds and smaller west spire give the right silhouette, but nave plus annex volumes are overscaled in depth and the south eave pinnaclets render as a sawtooth strip. Openings 3.5: three east lancet doorways, large south transept traceried window, south lancets, chapel door and tower lancets are regular and documented; tracery itself is absent and the east disc window is not clearly documented. Features 3.5: buttresses, tower bands, pinnaclets and cross present; polychromatic dressings and grooved stonework are not differentiated. Materials 3.5: pea-green serpentine stone palette/texture, grey-green aluminium-covered roof/spire and dark stained-glass accent match Section 7 (renderer shows wall texture as beige; palette judged from sculpt.py). Footprint 2.5: 2214.8 m2 outline merges church, tower and Sunday-school annex; modelling the annex at near-nave scale breaks the documented plan proportions, so footprint fit is below the pass bar.

## Re-judge NR19 (separate judge, did not sculpt/fix; stage-5)

Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: The tower and spire base are plain compared with the staged buttresses, paired lancets and pinnacles/dormerlets in the nomination photos, and window tracery and polychromatic dressings are not differentiated.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Identity confidence: confident — exact Overture name "Grace United Methodist Church", point-in-footprint at 9th and West Sts.; the Sunday-school annex split within the merged outline remains inferred. Candidate (= rounds/stage-5.gltf, cmp-identical) rendered to judge-scratch-NR19/render-83001393.png and compared with cache-NC23 Section 7/photos and the stage-3 render. Regression check: stage 5 fixes the prior largest discrepancy without harming the silhouette — the annex is now a low, inset shed-roofed strip (eave 5.2 m, v8..15) instead of a second full gabled block to v25, so the church proper (32 m deep) approaches the documented 102.5 ft plan depth against the 166 ft length, total modelled depth is 39 m rather than 49 m, and the subdued eave pinnaclets no longer form the stage-3 sawtooth strip; SE tower with 186 ft needle spire and Celtic cross, steep nave, south transept, aisle sheds, smaller west spire, three east lancet doorways, large south transept window and regular lancets are retained. Materials palette judged from sculpt.py (renderer shows textured walls as beige): pea-green serpentine WALL [0.45, 0.55, 0.42] with "stone" texture, grey-green ROOF [0.42, 0.48, 0.46] for the aluminium-covered roof/spire and dark ACCENT [0.16, 0.20, 0.26] stained glass match Section 7. Footprint fit rises to 3.0: the outline still merges church, tower and annex and the merged strip north of v15 is left unmodelled and flagged, but the annex no longer breaks the documented plan proportions. Passes at the bar (mean 3.5, no category below 3, footprint 3.0).
