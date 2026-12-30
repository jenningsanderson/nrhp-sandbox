---
nrhp_ref: 03000749
name: Upson, Pearl, House
state: nevada
county: washoe
city: Reno
address: 937 Jones St.
gers_id: bf699287-0302-487e-852c-66a65b437950
overture_version: 3
status: finished
held_reason: null
lon: -119.82472795
lat: 39.52221530833334
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000749
sculpt: sculpt.py
anchor:
  lon: -119.82472795
  lat: 39.52221530833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000d000000f2f33a3dcaf45dc00f3b9d75d7c24340c81869f3c9f45dc0d4fa1175d5c24340b8fb66acc7f45dc0c8d68e3dd6c24340a0d0a1c2c7f45dc0eb0896d9d6c243405eb3017dc7f45dc033fd12f1d6c243408e65b098c7f45dc0565d2cb1d7c24340066e3887c6f45dc0742e200fd8c24340d040d1e1c6f45dc055f59782dac24340ab7bbf2cc8f45dc0d8ed5811dac24340ab64b61ac8f45dc00eedad92d9c243409378d4f3c9f45dc0d87dc7f0d8c24340da102dc3c9f45dc021a68e9fd7c24340f2f33a3dcaf45dc00f3b9d75d7c24340
  bbox:
  - -119.8248437
  - 39.5221392
  - -119.8246172
  - 39.5222934
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 03000749 — Upson, Pearl, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Pearl Upson House 2-story red brick common bond rock foundation, rectangular, gable-on-hip roof vent west gable, small gable over two-story bay south front, single-story hipped kitchen east, boxed eaves, one chimney north, wrap porch west+south hipped roof 4 Doric columns west square shingle columns south shingle railing, 1/1 sash. Photo1 brick house wrap porch, hip/gable roof.

## Match decision

Top bf699287 score37.0 dist3.0m area194m2 score>=34 accepted.
Chosen GERS `bf699287-0302-487e-852c-66a65b437950` v3, score 37.0, dist 3.0 m,
area 194.2 m². Anchor = footprint ring vertex-mean (-119.82472795, 39.52221530833334),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -9.5..9.5 m, v -6.4..6.4 m
   at 12°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.52, 0.27, 0.2, 1] (brick), roof [0.32, 0.29, 0.27, 1], accent [0.9, 0.87, 0.8, 1].
Eave 6.4 m, total 9.2 m (nomination/photo proportion;
Overture height 5.026802062988281).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 03000749 Upson, Pearl, House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: West gable vent and porch column/railing distinction (Doric vs shingle) are weak; small front gable is muddled.
footprintProblem: none

## Assessment
Red-brick two-story house, gable-on-hip roof, south bay, east kitchen wing and wrap porch match photo/text; footprint fit good.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Clarify gable vent, porch columns/railings and bay gable.
