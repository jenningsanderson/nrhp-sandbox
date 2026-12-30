---
nrhp_ref: 01000587
name: Bethel AME Church
state: nevada
county: washoe
city: Reno
address: 220 Bell St.
gers_id: 1aada9f4-3edf-457b-b7e6-34c57eb04a79
overture_version: 1
status: finished
held_reason: null
lon: -119.82111685714287
lat: 39.52603378571428
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000587
sculpt: sculpt.py
anchor:
  lon: -119.82111685714287
  lat: 39.52603378571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 0103000000010000000800000076e84f768ef45dc003aa245756c34340173fd7088ef45dc0b14170a653c34340c9e946b38df45dc05e7127c753c34340f351eba28df45dc07024d06053c3434066ff97c68af45dc04c1aa37554c34340068195438bf45dc0f70fd88b57c34340587380608ef45dc0d425885f56c3434076e84f768ef45dc003aa245756c34340
  bbox:
  - -119.8211952
  - 39.525982
  - -119.8209702
  - 39.5261092
publishable: true
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 01000587 — Bethel AME Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1910 church enlarged 1941, 1,782sqft rectangular brick (running bond), gabled asphalt roof, cross at front gable peak, four Gothic pointed-arch stained-glass windows south, flat-roof enlarged vestibule with side entry, 7 concrete stairs, flattened-arch oculus, raised basement. Photo1 front gable+cross.

## Match decision

REASSIGNED: top b02ed082 1401m2 merged modern building north rejected; chosen 1aada9f4 score37.4 dist2.6m area184m2 matches 1,782sqft=165m2 nomination area.
Chosen GERS `1aada9f4-3edf-457b-b7e6-34c57eb04a79` v1, score 37.4, dist 2.6 m,
area 183.6 m². Anchor = footprint ring vertex-mean (-119.82111685714287, 39.52603378571428),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -8.5..8.5 m, v -5.2..5.2 m
   at 13°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.48, 0.24, 0.18, 1] (brick), roof [0.28, 0.26, 0.26, 1], accent [0.85, 0.8, 0.7, 1].
Eave 5.2 m, total 8.6 m (nomination/photo proportion;
Overture height None).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 01000587 Bethel AME Church

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Front vestibule/entry and flattened-arch oculus are simplified; raised basement/stairs barely read.
footprintProblem: none

## Assessment
Rectangular brick gabled church, front cross, four Gothic south windows and flat-roof vestibule match photo/text; reassigned 184 m2 footprint converges with 1,782 sq ft.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Sharpen oculus, vestibule side entry and seven-stair/raised-basement reading.
