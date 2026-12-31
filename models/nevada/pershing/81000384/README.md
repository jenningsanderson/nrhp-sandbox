---
nrhp_ref: 81000384
name: Marzen House
state: nevada
county: pershing
city: Lovelock
address: S of Lovelock
gers_id: 82fa3191-1429-4f20-8da5-5e78fa630c49
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -118.4823597
lat: 40.170448225
eave_height_m: 6.9
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000384
anchor:
  lon: -118.4823597
  lat: 40.170448225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008dcaf21ae09e5dc0123f106ad015444010d72082e09e5dc025c4a6dfcf154440b278fbbdde9e5dc0209d15accc15444054d856fddb9e5dc0b997eab8d0154440593332c8dd9e5dc029756e7fd315444047dcad76de9e5dc08e9c3bb0d2154440bd512b4cdf9e5dc06417563bd4154440167d4ff6e09e5dc0f4c308e1d11544408dcaf21ae09e5dc0123f106ad0154440
  bbox:
  - -118.4824806
  - 40.1703086
  - -118.4821771
  - 40.1705393
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 81000384 — Marzen House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Marzen House / Big Meadow Ranch House (1875), S of Lovelock (25 Marzen Ln).
Evidence: NPS Text Section 7 + Photos pp.1-5 viewed. Two-story symmetrical
Italianate house, low-pitched hipped roof, ornate jigsaw window moldings and
cornerboards, shiplap originally white, stilted segmental-arch moldings over
1/1 double-hung windows, Victorian double doors + transom, five-bay facade
covered full first-floor length by screened porch (square columns, brackets,
fretwork cornice), one-story rear addition 20x30 ft shiplap hipped roof,
house 30x40 ft, central hall plan. Moved 1.5 mi to museum site.
MATCH FLAG (oversize named footprint): chosen 82fa3191 'Marzen House Museum'
(344.7 m2, 14.8 m, score 44.5, name-sim 0.77) by name/address convergence;
polygon far larger than 30x40 ft house + 20x30 ft addition + porch
(~190 m2) — merged/oversize, model rooted in its axes at documented size.
Rejected c59b7cff ML square (184.1 m2, 1.7 m) west of point as unnamed
neighbour despite size fit. Anchor unverified.
Frame u=NE along facade, v=NW; porch front +v, addition -v.

## Match decision

82fa3191 'Marzen House Museum' score 44.5 (name-sim 0.77, 14.8 m) chosen by name/address convergence over nearer unnamed ML c59b7cff (184.1 m2, 1.7 m, score 38.3). Footprint 344.7 m2 oversize vs documented house+addition+porch — footprintProblem candidate, anchor unverified. Anchor = footprint ring vertex-mean (-118.4823597, 40.170448225),
never the NRHP point. Footprint 344.7 m2, dist 14.8 m,
score 44.5, sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.9 m, total 8.7 m. Eave 6.9/hip ridge 8.7 m two-story Italianate from Photos 1-2 proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round, HELD judge)

Largest first: footprint remains merged/oversize (too-big retained, polygon not split -- index/GERS unchanged); documented-size model offset (+1.2 u, +1.4 v) to root in the northern house lobe of the polygon, explicitly not scaled up to fill it, anchor still footprint vertex-mean/unverified. Porch screening lightened (pale knee panel, narrower screens), fretwork cornice row and column brackets added, segmental-arch window moldings, eave brackets all sides, cornerboards strengthened, rear upper windows added, hip lowered (ridge 8.35 m). Centre upper small window verified in Photos 1-2 and kept/resized. Regression check vs stage 3 (render): five-bay facade, porch and rear addition rhythm unchanged.

## Judge reviews

# Judge review — 81000384 Marzen House

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/photos: two-story symmetrical Italianate, low hip roof, five-bay facade, full-length screened porch, segmental-arch 1/1 windows, jigsaw moldings/cornerboards, rear hipped addition, white shiplap. Render front/porch/addition read well; hip a bit steep, screened porch dark solid panels, jigsaw ornament token, rear upper wall blank, centre upper small window dubious.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 4, openings 4, features 3, materials 4, footprint 2.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Chosen named footprint 344.7 m2 is merged/oversize vs documented 30x40 ft house + 20x30 ft addition + porch (~190 m2); model is at documented size so it does not fill/root in the footprint polygon, anchor unverified.
footprintProblem: too-big

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Resolve footprint: split/trim merged museum polygon or document model-within-oversize-footprint with corrected anchor; do not scale house up to fill it. Then lighten porch screening, add segmental arch moldings/brackets/fretwork, check centre upper window against photos.

## Independent re-judge — stage-5 candidate (HELD fix round)

Independent re-judge (did not sculpt, judge stage 3, or fix), Nevada
tranche 1-0. Evidence: nomination Section 7 (30x40 ft two-story
symmetrical Italianate, low hip roof, five-bay facade, full-length
screened porch, stilted segmental-arch moldings over 1/1 windows,
jigsaw moldings/cornerboards, 20x30 ft rear hipped addition, white
shiplap) + Photos 1-5 in tranche cache, README match record,
depth-buffer renders of candidate vs stage-3. Fix verified: porch
screening lightened with pale knee panel, fretwork cornice and column
brackets added, segmental-arch moldings/cornerboards/eave brackets
strengthened, rear upper windows added, hip lowered, centre upper
small window kept per Photos 1-2, documented-size model offset into
the northern lobe of the oversize polygon rather than scaled up.
Regression check vs stage 3: five-bay facade, porch and rear addition
rhythm unchanged and regular, BUT the new window arches read pointed/
Gothic rather than stilted segmental — an opening-shape regression
against Section 7/photos. Walls read tan/cream rather than white.
Re-Judge scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Chosen named footprint 344.7 m2 remains merged/oversize vs documented house+addition+porch (~190 m2), so the documented-size model does not root in/fill the polygon and the anchor is unverified; pointed window arches also regress from segmental.
footprintProblem: too-big
