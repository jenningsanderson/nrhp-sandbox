---
nrhp_ref: 1049047
name: Midas Schoolhouse
state: nevada
county: elko
city: Midas
address: Second St., two blks east of Main St.
gers_id: 896f2838-b1f6-4556-85b2-83bec74840fb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.7956405375
lat: 41.242286225
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000727
anchor:
  lon: -116.7956405375
  lat: 41.242286225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f3c98ae1ea325dc0942f6821019f4440a08614a8ea325dc0e008f76f039f44400bad985beb325dc034356497039f4440c9d4134ceb325dc081e61835049f444046216ef3eb325dc016d4015a049f4440e7183504ec325dc0282b86ab039f4440d406cce8ec325dc00a12dbdd039f4440feca9420ed325dc05e3013a0019f4440f3c98ae1ea325dc0942f6821019f4440
  bbox:
  - -116.7957231
  - 41.242222
  - -116.7955723
  - 41.2423203
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: 2ef486dc-d918-4bbf-886d-27f1dee7cb58
  rejudge_agent: 49ca8180-eeb6-420e-8b70-31c6d226e2e4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000727 — Midas Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Midas Schoolhouse (1927-28), Second St, Midas.
Evidence: NPS Text Section 7 + Photos pp.1-2 viewed (snow). Small
~1,400 sq ft north-facing rectangular building, small central vestibule
projecting ~5 ft beyond facade, rear storeroom/restroom/furnace in former
coal/wood bins, cross-gabled roof (wood shakes, now composition shingles),
horizontal shiplap, raised concrete foundation, bank of five tall 6/6
double-hung windows in north elevation of each classroom, double glass door
(10 lights each) into vestibule, two small 1/4 fixed windows W and E
elevations, small square belfry with gable roof atop roof at west end.
Two outhouses at rear corners + playground equipment are separate resources,
not modelled.
MATCH FLAG (reassigned, identity concern): no candidate <=25 m or score>=34;
chosen 896f2838 (97.8 m2, 32.8 m W of NRHP point, score 7.2) by size/shape
convergence (11.6 m long main block + north vestibule protrusion in outline,
closest to ~130 m2 stated); rejected bd4e7baa (65.4 m2, 30.6 m) and
28bcc620 (58.5 m2) as too small/house-like. Anchor unverified.
Frame u=east, v=north (front +v).

## Match decision

Reassigned by size/shape, flagged: nearest bd4e7baa (65.4 m2, 30.6 m, score 9.4) and 28bcc620 (58.5 m2, 38.9 m) rejected as too small for ~1,400 sq ft school; chosen 896f2838 (97.8 m2, 32.8 m, score 7.2) with north vestibule protrusion. No candidate meets score>=34 or <=25 m — footprintProblem/identity candidate, anchor unverified. Anchor = footprint ring vertex-mean (-116.7956405375, 41.242286225),
never the NRHP point. Footprint 97.8 m2, dist 32.8 m,
score 7.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.7 m, total 6.4 m. Eave 3.7/ridge 5.7 m, belfry top 6.4 m from Photo 1 proportion (tall classroom windows, door); no Overture height used (3.29 m ML rejected).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round, HELD judge)

Largest first: main block shrunk/re-rooted to 11.4x8.2 m + 3.0x1.5 m vestibule (~98 m2) on the 97.8 m2 trace, vestibule on its north bump; identity/footprint still unverified (unsure-match retained, no candidate met threshold). Belfry enlarged/raised clear of ridge at west end (total now 7.0 m), invented rear tall windows removed (two small high service windows, labelled inference), roof overhang trimmed 0.55->0.35 m. Regression check vs stage 3 (render): five-window classroom banks and vestibule regular/unchanged in rhythm, no irregular openings introduced.

## Judge reviews

# Judge review — 04000727 Midas Schoolhouse

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/photo 1: north banks of five tall 6/6 windows each classroom, central projecting vestibule, double glass door, small 1/4 side windows, cross-gable, shiplap. Front banks/vestibule are correct and regular; rear three tall windows are invented (rear is storeroom/restroom/furnace), roof overhang pointed/excessive, belfry barely reads.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 3, openings 4, features 2, materials 4, footprint 2.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 3/4/2/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity/footprint unverified: no candidate <=25 m or score>=34; chosen 97.8 m2 at 32.8 m vs ~1,400 sq ft (~130 m2), and model main block 12x9 m + vestibule exceeds that trace. Belfry is sunk/small in roof vs documented small square gabled belfry at west end.
footprintProblem: unsure-match

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Verify which footprint is the schoolhouse (address Second St, vestibule protrusion, size) or flag no-model/unsure; raise/enlarge belfry clear of ridge at west end, remove/reduce invented rear tall windows, trim roof overhang to photo.

## Independent re-judge — stage-5 candidate (HELD fix round)

Independent re-judge (did not sculpt, judge stage 3, or fix), Nevada
tranche 1-0. Evidence: nomination Section 7 + Photos 1-2 (snow) in
tranche cache, README match record, depth-buffer renders of candidate
vs stage-3 from four azimuths (pipeline painter-sort diagonals not
scored). Fix verified: main block re-rooted smaller on the 97.8 m2
trace, belfry enlarged/raised clear of the ridge at the west end,
invented rear tall windows replaced by two small high service windows,
roof overhang trimmed. Regression check vs stage 3: five-window
classroom banks and central vestibule keep their regular rhythm, no
irregular/overlapping openings introduced; silhouette detail (belfry,
vestibule gable/sign, stairs) reads better. Remaining: front banks read
as near-continuous glazing rather than five distinct 6/6 sash with wall
piers, roof mass still heavy/pointed at the eaves, belfry slightly
dormer-like, and identity is still unverified — no candidate met
<=25 m or score>=34 and the trace (97.8 m2) is well under the stated
~1,400 sq ft (~130 m2).
Re-Judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Footprint identity unverified (unsure-match): chosen 97.8 m2 trace at 32.8 m, score 7.2, vs documented ~130 m2 schoolhouse; model now fits the trace but the trace itself is not confirmed as the schoolhouse.
footprintProblem: unsure-match
