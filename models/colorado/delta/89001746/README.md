---
nrhp_ref: 89001746
name: Curtis Hardware Store
state: colorado
county: delta
city: Paonia
address: 228 Grand Ave.
gers_id: 23a92064-7bc6-4555-98c9-8fa5276f55d0
overture_version: 1
status: finished
held_reason: null
lon: -107.59815572
lat: 38.86817216
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001746.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001746.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001746
sculpt: sculpt.py
anchor:
  lon: -107.59815572
  lat: 38.86817216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000b9a8161145e65ac026e318c91e6f4340d1eae40c45e65ac07ef49727216f4340a5e9fd9048e65ac08a2c8837216f43400345871b4be65ac0d725f444216f4340b66224204be65ac07f1475e61e6f4340b9a8161145e65ac026e318c91e6f4340
  bbox:
  - -107.5983353
  - 38.868127
  - -107.5979645
  - 38.8682028
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001746 — Curtis Hardware Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (west facade + storefront detail))

Two-story red-brick Victorian commercial building on one city lot, rectangular plan, flat roof sloping to rear. Cast-iron storefront set off-centre: recessed double-door entry, display windows with clerestory above and kick plates, ornate iron pilasters. Second floor oriel/bay windows with engaged Doric columns between, embossed tin frieze, bracketed cornice with round-arched parapet at centre, side stair door.

## Match decision

Point-in score 90.0; 32.1×8.0 m narrow-lot strip matches facade photo width/depth. Adjacent strips north/south are neighbouring Grand Avenue buildings.
Chosen GERS `23a92064-7bc6-4555-98c9-8fa5276f55d0` v1, score 90.0, dist 0.0 m,
area 258 m², sources OpenStreetMap, Overture height None.
Anchor = footprint ring vertex-mean (-107.59815572, 38.86817216), never the NRHP point [-107.59833061399996, 38.868182337000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.1×8.0 m block (u at -0.7°, front W), narrow 2-story flat-roof block, arched centre parapet.
2. Openings/features: storefront, oriel upper windows, stair door.
3. Refinement: cornice/frieze bands, pilasters.

Heights eave 8.2 m / total 9.4 m — Eave 8.2m/total 9.4m parapet; 12ft+ retail ceiling + apartment floor, photo proportion.
Gaps/inference: Rear stair/apartment entrance simplified; party walls blank. Mapillary not used.

## Judge reviews

# Independent judge — delta/89001746

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: Oriel bay/engaged columns and cast-iron storefront detail coarse on narrow west facade; long party walls blank.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
