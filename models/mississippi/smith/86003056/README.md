---
nrhp_ref: '86003056'
name: Taylorsville Signal Office and Watkins General Store
state: mississippi
county: smith
city: Taylorsville
address: 326 Eureka St.
gers_id: 90e36700-d7e6-4598-bf93-b4627d50b11d
overture_version: 1
status: finished
held_reason: null
lon: -89.4277335
lat: 31.8285885
eave_height_m: 3.7
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003056
sculpt: sculpt.py
anchor:
  lon: -89.4277335
  lat: 31.8285885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f8c264aa605b56c09fc9fe791ad43f40b130444e5f5b56c09fc9fe791ad43f40b130444e5f5b56c054e57b4622d43f40f8c264aa605b56c054e57b4622d43f40f8c264aa605b56c09fc9fe791ad43f40
  bbox:
  - -89.427775
  - 31.828529
  - -89.427692
  - 31.828648
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003056 — Taylorsville Signal Office and Watkins General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Rectangular frame store 49x22ft, three bays wide, front/rear gables, tin roof, cement-block piers; full-width front porch on wood posts with corrugated-tin shed roof, central double doors flanked by storefront windows with beaded-board panels below, 4/4 sash elsewhere, rear single door flanked by windows, one window each side, painted gable sign 'Watkins Museum / Taylorsville Signal' (lettering not modelled). Photos 1,3,5 exterior viewed.

## Match decision

Chosen GERS `90e36700-d7e6-4598-bf93-b4627d50b11d` v1, score 35.0, dist 5.0 m,
area 103.7 m², sources OpenStreetMap. Score 35.0 dist 5.0m margin 8.3 over 320.1m2 neighbour east; 103.7m2 7.9x13.2m fits 22x49ft (6.7x14.9m) allowing porch/ML error. Front north per photo caption (front+east elevations).
Anchor = footprint ring vertex-mean (-89.4277335, 31.8285885), never the NRHP point
(-89.42764849799994, 31.828502779000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.9×13.2 m frame (u at 0°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 3.7 m / total 5.8 m from nomination/photo
proportion. Held/identity flags: sign lettering not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Solid black gable sign slab removed - gable left plain white, painted lettering not modelled; front windows split into paired 4/4 sash with beaded-board panels beneath; side/rear windows enlarged to photo height; cement-block piers added under the raised floor. Regression/detail: three-bay rhythm, porch and massing (judge massing 4) unchanged.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Taylorsville Signal Office and Watkins General Store (86003056)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 2.5
- Materials/colour: 3.5
- Footprint fit: 3.5

Final scores: 4/3/2.5/3.5/3.5 = 3.30
Verdict: HELD
footprintProblem: none

Largest discrepancy: The gable sign is a solid black slab floating across the front gable; in the photos the lettering is painted directly on the white gable ('Watkins Museum / Taylorsville Signal').

## Evidence comparison

Section 7 and Photos 1,3,5: rectangular frame store 49x22 ft, three bays, front/rear gables, tin roof, cement-block piers, full-width front porch on wood posts with corrugated-tin shed roof, central double doors flanked by paired 4/4 storefront windows with beaded-board panels below, rear single door flanked by windows, one window each side. Massing, porch and footprint (103.7 m2, 7.9x13.2 m) fit well; front windows are simplified to single wide openings without the panels below, side windows are small, and piers are not read. White frame/tin-roof palette is right.

## Specific fix instructions

1. Remove the black sign slab; leave the gable plain white (lettering not modelled) or apply a flush painted-sign panel in wall colour.
2. Split front windows into paired 4/4 sash with beaded-board panels beneath and enlarge side windows to photo height.

## Regression / detail pass

Openings are regular and counts correct; silhouette is right except the invented black sign slab, a detail-pass failure on the most photographed elevation.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Painted gable lettering ('Watkins Museum / Taylorsville Signal') is absent; otherwise massing, porch, paired 4/4 sash with panels, enlarged side windows and cement-block piers match Section 7/photos.
footprintProblem: none

Regression/detail pass: Stage-5 vs stage-3: black sign slab removed with no loss, three-bay rhythm regular; detail pass clean.
