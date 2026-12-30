---
nrhp_ref: 100005599
name: Trinity Episcopal Cathedral
state: nevada
county: washoe
city: Reno
address: 200 Island Ave.
gers_id: 5b2b5616-99dd-4849-8d92-89146a838c94
overture_version: 3
status: finished
held_reason: null
lon: -119.81467028947368
lat: 39.52372999473685
eave_height_m: 9.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005599
sculpt: sculpt.py
anchor:
  lon: -119.81467028947368
  lat: 39.52372999473685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 010300000001000000140000006aedc73725f45dc051d20d5e05c34340acc8e88024f45dc076e8aa2f01c343400163224a20f45dc0874d64e602c34340a26e563321f45dc049658a3908c343400734c7a821f45dc026bdb90908c34340e3152de521f45dc0e9cce26a09c34340b9c4910722f45dc09cd3765d09c34340b97cda9722f45dc0e8ee84a80cc343400cee62f522f45dc02982ee810cc343409bbf531223f45dc0c42c0f2d0dc3434077fddd9623f45dc08e475ff70cc3434000cadfbd23f45dc08856ddd90dc34340c9c7ee0225f45dc0ac1853550dc343400b5b58dc24f45dc0b209d5720cc34340bdd4192925f45dc09a99f4520cc343402f03290c25f45dc095aeaaa80bc34340c9682e8125f45dc07106da780bc34340d647968224f45dc07aaddfa705c343403bc8ebc124f45dc0747ade8d05c343406aedc73725f45dc051d20d5e05c34340
  bbox:
  - -119.8147891
  - 39.5234737
  - -119.8144708
  - 39.5238602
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

# 100005599 — Trinity Episcopal Cathedral

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Substitute SHPO nomination summary (NPS PDF not digitized): Late Gothic Revival poured concrete resembling stone, tall steep front gable, square bell tower, primary gabled mass shed side aisles/chapel, pointed-arch doors/windows stained glass carved wood doors, belt course crypt/main, nave N-S transept E-W, buttressed aisles. Text-only substitute, no photo viewed.

## Match decision

Top 5b2b5616 score120 point-in+polygon overlap area722m2 name/overlap accepted; parish house separate candidate not modelled.
Chosen GERS `5b2b5616-99dd-4849-8d92-89146a838c94` v3, score 120.0, dist 0.0 m,
area 722.0 m². Anchor = footprint ring vertex-mean (-119.81467028947368, 39.52372999473685),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -11..11 m, v -19..19 m
   at 15°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.78, 0.74, 0.66, 1] (ashlar), roof [0.38, 0.36, 0.34, 1], accent [0.45, 0.38, 0.3, 1].
Eave 9.5 m, total 15.5 m (nomination/photo proportion;
Overture height 8.399788856506348).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 100005599 Trinity Episcopal Cathedral

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Text-only substitute: bell-tower cap/cross and carved doors/buttress detail simplified.
footprintProblem: none

## Assessment
Late Gothic Revival steep gable, square bell tower, shed aisles, transept and pointed-arch openings match substitute summary; name/overlap footprint.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Add cross, buttresses, belt course and stained-glass door/window detail.
