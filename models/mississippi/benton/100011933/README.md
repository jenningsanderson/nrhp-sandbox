---
nrhp_ref: '100011933'
name: J. W. Crawford & Co. General Store
state: mississippi
county: benton
city: Hickory Flat
address: 1187 Spruce St.
gers_id: af43c4cd-f176-4036-a6b2-0f0547685984
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.1884355
lat: 34.6137028
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011933
sculpt: sculpt.py
anchor:
  lon: -89.1884355
  lat: 34.6137028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d4a29982104c56c002ab3473924e4140154d0c6e104c56c0cc12f81e894e4140dbb05c250e4c56c0190c642c894e4140cfa67e390e4c56c050a4a080924e4140d4a29982104c56c002ab3473924e4140
  bbox:
  - -89.1885077
  - 34.6135596
  - -89.1883634
  - 34.6138459
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 2.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011933 — J. W. Crawford & Co. General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NOT DIGITIZED: NPS Text/Photos PDFs are 1,965-byte placeholders. Substitute web evidence (MDAH, searched 2026-12-31): built 1913, highly intact early-20th-century country general store (also Rowland Cash/Bowlin). Modelled as long one-story frame country store with false-front parapet, storefront glazing + double door, porch/awning posts, sparse side windows, gable roof behind parapet; material/colour inferred.

## Match decision

Chosen GERS `af43c4cd-f176-4036-a6b2-0f0547685984` v4, score 37.0, dist 3.0 m,
area 404.0 m², sources Microsoft ML Buildings. Score 37.0 dist 3.0m but margin only 2.3 over 174.2m2 building immediately north (34.7, 5.3m): identity is NOT certain. Chosen 404.0m2 12.8x31.5m long deep plan fits a general store; north alternative explicitly flagged for judge/rematch. Assumptive identity.
Anchor = footprint ring vertex-mean (-89.1884355, 34.6137028), never the NRHP point
(-89.18845399999998, 34.61387200000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8×31.5 m frame (u at 0°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.6 m / total 6.8 m from nomination/photo
proportion. Held/identity flags: not-digitized nomination; weak margin 2.3 - possible wrong building; materials inferred. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

IDENTITY REMATCH NEEDED (flagged, not done - no index edit in this round): chosen 404 m2 building beat the 174.2 m2 northern alternative by only 2.3 and nomination is not digitized, so this may be the wrong building. Stage-5 only strips invented specifics: sign band and chimney removed, side windows four->two per side, rear windows removed, false-front height lowered; remaining storefront/awning/materials labelled inferred. Do not re-judge as passable until MDAH/nomination record or dated photo confirms which footprint is the Crawford store.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — J. W. Crawford & Co. General Store (100011933)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 2.5
- Openings/bays: 2.5
- Features: 2.5
- Materials/colour: 2.5
- Footprint fit: 1.5

Final scores: 2.5/2.5/2.5/2.5/1.5 = 2.30
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: Identity is not established: the chosen 404 m2, 12.8x31.5 m building beat the building immediately north by a margin of only 2.3 (score 37.0 vs 34.7), and with a not-digitized nomination the long false-front store modelled here may be the wrong building.

## Evidence comparison

README substitute evidence (MDAH): 1913 highly intact country general store. The model is a generic long one-story frame store — false-front parapet, storefront glazing, double door, awning posts, sign band, sparse side windows, gable behind parapet — with material/colour, bay counts, sign band and chimney all inferred. Nothing in the available evidence verifies that this footprint, rather than the 174.2 m2 northern alternative, is the Crawford store, nor that the store is 31.5 m deep.

## Specific fix instructions

1. Rematch first: obtain the nomination/MDAH record or dated photo, compare both candidate footprints against address, orientation and storefront evidence, and only then re-sculpt.
2. Remove or evidence-label the invented sign band, chimney and side-window rhythm; verify false-front height and awning form.

## Regression / detail pass

Regular side windows and storefront symmetry are invented; silhouette is a generic false-front store, not yet identifiable as this store — identity uncertainty caps every category.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2.5/2.5/3/2.5/1.5 = 2.40
Verdict: HELD
Largest discrepancy: Identity not established: chosen 404 m2 building beat the northern alternative by only 2.3 with a not-digitized nomination, so this generic inferred false-front store may be the wrong building.
footprintProblem: unsure-match

Regression/detail pass: Stage-5 vs stage-3: invented sign band/chimney/side rhythm stripped, no regression; remaining storefront/awning/materials are inferred.
