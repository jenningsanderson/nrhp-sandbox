---
nrhp_ref: '13001082'
name: Humphreys County Courthouse
state: mississippi
county: humphreys
city: Belzoni
address: 102 Castleman St.
gers_id: ef455179-1a9c-44e1-94d4-03e1049d1d2d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.487947
lat: 33.1772833
eave_height_m: 14.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001082
sculpt: sculpt.py
anchor:
  lon: -90.487947
  lat: 33.1772833
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000947e67203b9f56c06be56f8cae964040e837a7ed3a9f56c0f2e1a30fa79640400edeb29e359f56c04b6f2475a7964040555c6622369f56c0d6ccb5c3ba964040d4a304583f9f56c053646314ba9640406f23af183f9f56c0b18bfdc0b0964040acebab063c9f56c064eeb5fbb0964040e7a7380e3c9f56c0bd619115b2964040fa2f6bbd3a9f56c02ed5bb2eb2964040534abec83a9f56c0983dbfdeb396404084a91c49389f56c0bce58f0eb4964040847b0a25389f56c0f4c87ac5ae964040947e67203b9f56c06be56f8cae964040
  bbox:
  - -90.4882412
  - 33.1769733
  - -90.4876477
  - 33.1775746
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13001082 — Humphreys County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

T-shaped Beaux-Arts courthouse, three stories on raised ground floor, flat roof, yellow brick with cast-stone/terra-cotta trim; north primary elevation seven bays, shallow porch on eight fluted Doric columns, three bronze double doors, inscribed entablature/frieze, recessed third floor with dentil cornice; west/east cross-wing ends three bays, south stem three bays with tall blind upper windows. Section 7 + embedded exterior photos/plans viewed (Photos PDF is a 1-page log).

## Match decision

Chosen GERS `ef455179-1a9c-44e1-94d4-03e1049d1d2d` v4, score 90.0, dist 0.0 m,
area 2374.6 m², sources Microsoft ML Buildings. Point-in-footprint score 90.0; 2,374.6m2 ML footprint is oversize/merged in outline detail but extents/T-plan and point agree; modelled T inside footprint extents, footprint_problem flagged in notes for judge.
Anchor = footprint ring vertex-mean (-90.4879470, 33.1772833), never the NRHP point
(-90.48788808099994, 33.17740986800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 52×63 m frame (u at 0°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 14.0 m / total 14.6 m from nomination/photo
proportion. Held/identity flags: oversize/merged ML outline detail; lettering/eagle cartouches not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

T rescaled to plan/photo proportions inside the merged ML outline (north front 38 m, ~2.7x its 14 m height; stem narrowed 26->14 m and centred; extents ~38x50 m vs 52x63 m); eight Doric columns spread across the seven bays, windows/doors enlarged to facade scale, raised ground floor with water table, porch platform and wide 8-step stair added, roof slabs pulled to no-overhang, eagle panels framed with bronze inset. Footprint remains merged/too-big for remapping (flagged, no index edit). Regression/detail: 7-bay rhythm retained, now at correct spacing.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Humphreys County Courthouse (13001082)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 2.5
- Openings/bays: 2.5
- Features: 2.5
- Materials/colour: 3.5
- Footprint fit: 2

Final scores: 2.5/2.5/2.5/3.5/2 = 2.60
Verdict: HELD
footprintProblem: merged

Largest discrepancy: The model is built to the oversize merged ML outline (52x63 m extents, 2,374.6 m2): the seven-bay north front, eight Doric columns and three bronze doors are compressed into the centre of an over-wide facade with blank ends and tiny windows.

## Evidence comparison

Section 7, plans and exterior photos: T-shaped Beaux-Arts courthouse, three stories on a raised ground floor, flat roof, yellow brick with cast-stone/terra-cotta trim, seven-bay north elevation with shallow porch on eight fluted Doric columns, three bronze double doors, inscribed entablature, recessed third floor with dentil cornice, three-bay cross-wing ends and south stem with tall blind upper windows. The T and recessed third floor are present but the stem is too wide/offset, roof slabs overhang, eagle panels are plain slabs, and window size/spacing are wrong at this scale. Yellow-brick/cast-stone palette is right; footprint is oversize/merged in outline detail despite point-in agreement.

## Specific fix instructions

1. Rescale the T to plan/photo proportions (north facade roughly three times its height, narrower stem) inside a corrected outline; record the ML footprint as merged/too-big for remapping.
2. Enlarge windows/doors to facade scale, spread the eight columns across the seven bays, and add the raised-ground-floor/stair read from the photos.

## Regression / detail pass

Bay rhythm is documented in count but not in spacing — regularity at the wrong scale; silhouette is a flattened T slab rather than a raised, column-fronted courthouse.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Oversize merged ML outline (2,374.6 m2) still roots the model; rescaled T, eight columns across seven bays, raised floor and stair now read, but recessed third floor/entablature and eagle panels remain weak against plans/photos.
footprintProblem: too-big

Regression/detail pass: Stage-5 vs stage-3: bay spacing corrected to facade scale, no regularity regression; roof slabs no longer overhang.
