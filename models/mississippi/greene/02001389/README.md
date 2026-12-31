---
nrhp_ref: 02001389
name: Vernal Presbyterian Church
state: mississippi
county: greene
city: Lucedale
address: 455 McInnis-Vernal Rd.
gers_id: 15170e82-fc4e-438a-bea9-c7c017e5ade6
overture_version: 4
status: finished
held_reason: null
lon: -88.6117746
lat: 31.0347613
eave_height_m: 5.8
total_height_m: 19.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001389
sculpt: sculpt.py
anchor:
  lon: -88.6117746
  lat: 31.0347613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002104e44b282756c0bd93aa48e0083f404ce88942262756c0a57fee70e0083f40e0be6955262756c07bc102f3eb083f40b6dac35e282756c0bd546ccceb083f402104e44b282756c0bd93aa48e0083f40
  bbox:
  - -88.611839
  - 31.0346723
  - -88.6117102
  - 31.0348503
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001389 — Vernal Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1906-08 one-story vernacular Gothic Revival frame church, white lap siding, steep 18/12 composition-shingle gable-front roof, south foyer tower ~55ft with open belfry and steep steeple to ~65ft, double entry flanked by two Gothic-arch 2/2 colored-glass windows, five Gothic windows each east/west sanctuary side, two on north; 1954/1974 Sunday-school/fellowship addition to north is a separate footprint and excluded. Photos 1-3 exterior viewed.

## Match decision

Chosen GERS `15170e82-fc4e-438a-bea9-c7c017e5ade6` v4, score 90.0, dist 0.0 m,
area 231.2 m², sources Microsoft ML Buildings. Point-in-footprint score 90.0, 11.9x19.4m sanctuary; reject 277.2m2 footprint 16m north as the later Sunday-school/fellowship addition.
Anchor = footprint ring vertex-mean (-88.6117746, 31.0347613), never the NRHP point
(-88.61177790599999, 31.034712200000058).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.9×19.4 m frame (u at 180°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 5.8 m / total 19.8 m from nomination/photo
proportion. Held/identity flags: addition excluded; tower height from nomination feet converted. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Double entry moved from blocked sanctuary wall into the tower front face with concrete steps; tower narrowed 3.4->2.7 m; flared steeple skirt added under a slimmed spire; Gothic lancets raised toward the eave (heads 5.2-5.3 m) keeping documented 2/5/5/2 counts; belfry rails on three sides. Regression/detail: bay rhythm unchanged, silhouette now reads tower-entry-steeple. Footprint fit was 4, no identity issue.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Vernal Presbyterian Church (02001389)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 2.5
- Features: 3
- Materials/colour: 4
- Footprint fit: 4

Final scores: 3/2.5/3/4/4 = 3.30
Verdict: HELD
footprintProblem: none

Largest discrepancy: The double entry door is placed in the sanctuary front wall directly behind the protruding foyer tower, so the principal entrance is blocked/invisible; the tower itself is too broad and its steeple is a broad pyramid without the flared skirt in the photos.

## Evidence comparison

Section 7: one-story gable-front Gothic Revival church facing south, 18/12 composition-shingle roof, ~55 ft foyer tower with open belfry, steeple to ~65 ft, double doors flanked by two Gothic 2/2 colored-glass windows, five Gothic windows on each sanctuary side, two on the north; 1954/1974 north addition is a separate footprint and correctly excluded. Counts are right but the Gothic windows are too short (model 1.6-4.6 m) against the tall lancets in Photos 1-2, and the entry must read in the tower base. White lap siding/grey roof/colored-glass accent palette is right; point-in-footprint match is strong, tower projecting modestly beyond the outline.

## Specific fix instructions

1. Move the double entry into the tower front face with its concrete steps, and narrow the tower; add the flared steeple skirt and slim the spire.
2. Raise the Gothic window heads toward the eave on front, sides and north, keeping the documented 2/5/5/2 counts.

## Regression / detail pass

Window counts and rhythm are regular and documented; silhouette is recognizably the church, but tower width, steeple profile and the missing entry are detail-pass failures.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: Tower/steeple still read narrow and tall against Photos 1-2 and lancet heads remain short of the eave, though the tower entry, flared skirt and 2/5/5/2 counts now read.
footprintProblem: none

Regression/detail pass: Stage-5 vs stage-3: entry moved into tower, tower narrowed, spire slimmed, windows raised; no regression, bay rhythm regular and documented.
