---
nrhp_ref: '80003258'
name: Czech Hall
state: oklahoma
county: canadian
city: Yukon
address: S of Yukon
gers_id: 9379561f-6c01-44e9-b467-e95601a1d2af
overture_version: 2
status: finished
held_reason: null
lon: -97.74294864
lat: 35.46871375
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003258.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003258.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003258
sculpt: sculpt.py
anchor:
  lon: -97.74294864
  lat: 35.46871375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000004cb1132906f58c0b6662b2ff9bb4140422c51ac896f58c0f2f4a512f9bb4140545227a0896f58c08f160c5300bc41405a2668388a6f58c04d55905500bc414030a7ba368a6f58c05fd4ee5701bc4140ffb7edd68d6f58c06a0cdf6701bc414029379bd88d6f58c0598d806500bc4140e0505326906f58c05388916f00bc414004cb1132906f58c0b6662b2ff9bb4140
  bbox:
  - -97.743176
  - 35.4685386
  - -97.742775
  - 35.4687929
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003258 — Czech Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1925 Czech Hall: large ramshackle frame meetinghouse, white lap siding, long gable roof, front gable with CZECH HALL sign, entrance portico on brick pedestals, small square windows along long sides, rear additions. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `9379561f-6c01-44e9-b467-e95601a1d2af` v2, score 90.0, dist 0.0 m, area 951.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 90 point-in area951.4, margin 90; identity confident, footprint includes additions. Anchor = footprint ring vertex-mean (-97.74294864, 35.46871375), never the NRHP point [-97.74286239899999, 35.46857854500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.7×27.4 m block on footprint PCA axes (u at 9.1°), gable_v roof, 1 storey(s).
2. Openings: 3 front bays, 8 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: porch_front, sign_band, steps, chimney1; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 5.0 m / total 8.0 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

## Judge reviews

# Judge — 80003258 Czech Hall
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: footprint includes additions
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1925 Czech Hall: large ramshackle frame meetinghouse, white lap siding, long gable roof, front gable with CZECH HALL sign, entrance portico on brick pedestals, small square windows along long sides, rear additions. Model: 1. Massing: footprint-rooted 34.7×27.4 m block on footprint PCA axes (u at 9.1°), gable_v roof, 1 storey(s). 2. Openings: 3 front bays, 8 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: porch_front, sign_band, steps, chimney1; wall/roof/accent palette from evidence; lettering not mo Match: score 90.0, dist 0.0 m, area 951.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 90 point-in area951.4, margin 90; identity confident, footprint includes additions. Anchor = footprint ring vertex-mean (-97.74294864, 35.46871375), never the NRHP point [-97.74286239899999, 35.46857854 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
