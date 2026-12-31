---
nrhp_ref: '85001859'
name: Kress, S. H., & Co., Building
state: arizona
county: santa_cruz
city: Nogales
address: 119--121 Morley
gers_id: 7f032724-fa7c-4d53-9671-005808c91b8c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.94063015
lat: 31.33350665
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001859.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001859.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001859
sculpt: sculpt.py
anchor:
  lon: -110.94063015
  lat: 31.33350665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e4f90ca837bc5bc0a9a3e36a64553f40cab95ee42fbc5bc08c8d2f9056553f40f4f68ce92ebc5bc06b5ca4f55c553f400e373bad36bc5bc0db70b3d36a553f40e4f90ca837bc5bc0a9a3e36a64553f40
  bbox:
  - -110.940897
  - 31.3333521
  - -110.9403633
  - 31.3336613
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001859 — Kress, S. H., & Co., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text inventory form + Photos PDF photo viewed. 1917-30 S.H. Kress & Co. Building, 2-story brick commercial, flat built-up roof, pedimented parapet with pressed-metal cornice below, fired brick above storefronts, decorative cast-stone keystones at flat-arch upper windows (original fenestration infilled wood), border brickwork, two symmetrical recessed storefront entries double doors, two symmetrical aluminum display bays, Kress signage (lettering not modelled, vertical blade sign in photo).

## Match decision

Chosen GERS `7f032724-fa7c-4d53-9671-005808c91b8c` v1, score 38.2, dist 1.8 m,
area 619.6 m², sources OpenStreetMap. identity_held reassignment: point-in 4e76baa3 area14625.5m2 explicitly rejected as merged block; chosen 7f032724 score38.2 dist1.8m area619.6m2, 50.8x12.2m deep lot with short Morley frontage at +u end, matching photo front width and documented depth. Openings on modelled front/side walls only.
Anchor = footprint ring vertex-mean (-110.94063015, 31.33350665), never the NRHP point
(-110.94072684199995, 31.333469683000033).

## Model / stages / palette / heights

1. Massing: deep brick block, flat roof, pedimented front parapet.
2. Openings/features: two storefront bays + recessed entries and upper flat-arch windows on front (+u) wall, side windows.
3. Refinement: pressed-metal cornice band, sign band + vertical blade sign slab, keystone discs.
5. Fix round (stage-5): stepped-box pediment replaced by wide triangular pedimented parapet across the Morley front with pressed-metal cornice and border-brick band; questionable long party-wall side windows removed, front bays/blade sign retained. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-25.4,25.4] v[-6.1,6.1] m, u at 152.6°),
not on the full footprint bounding box. Heights eave 8.2 m / total 9.4 m:
Eave 8.2m two-story, pedimented parapet total 9.4m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001859 (independent, az2-0 Santa Cruz)

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: short Morley frontage and stepped-box pediment do not reproduce the wide pedimented Kress facade in the photo
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001859.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Deep brick block, flat roof, two recessed storefront entries, display bays, four upper windows, cornice/sign bands, blade sign and keystone discs are attempted. Long side windows are questionable for a party-wall commercial block, pressed-metal cornice/border brickwork simplified, Kress lettering omitted. Detail check: blade sign present; upper bays regular.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: short Morley frontage on a deep 50.8x12.2m lot still underplays the wide pedimented Kress facade and brick/material distinction is generic
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Wide triangular pedimented parapet with pressed-metal cornice/border-brick band replaces stepped boxes and questionable party-wall side windows are removed. Recessed entries, display bays, upper windows, blade sign and keystones retained; lettering omitted.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
