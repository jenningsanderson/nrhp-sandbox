---
nrhp_ref: 1835236
name: Holly Gymnasium
state: colorado
county: prowers
city: Holly
address: N. Main St.
gers_id: ae26e562-358b-4756-b91c-1aade8dfd068
overture_version: 4
status: finished
held_reason: null
lon: -102.122270425
lat: 38.0551027875
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000344
sculpt: sculpt.py
anchor:
  lon: -102.122270425
  lat: 38.0551027875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000011d4df01d48759c02157ea5910074340db334b02d48759c099034e000f074340bc0e304ed78759c05842d2020f074340e58ddd4fd78759c073b6251708074340e375583cd08759c08bf8f31208074340b9f6aa3ad08759c06f84a0fe0e074340ee4bec90d18759c0044477ff0e07434024ec8090d18759c0f8d73c581007434011d4df01d48759c02157ea5910074340
  bbox:
  - -102.1225166
  - 38.0549339
  - -102.1220843
  - 38.0551865
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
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

# 07000344 — Holly Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF 1 page in cache)

Modified rectangular Niobrara limestone gymnasium 125×77 ft, regularly coursed ashlar, raised concrete foundation. Main gym 83×77 ft truncated gable asphalt roof; west lobby/classroom and east stage extensions 71×21 ft flat roofs stepped parapets with coping. Six-over-six sash sandstone lintels/sills, six windows west/east ends, fourteen north/south sides. West double-leaf entry with low stone steps/side walls.

## Match decision

Point-in score 90.0, margin 68.5.
Chosen GERS `ae26e562-358b-4756-b91c-1aade8dfd068` v4, score 90.0, dist 0.0 m,
area 949 m², sources Microsoft ML Buildings, Overture height 2.949164867401123.
Anchor = footprint ring vertex-mean (-102.122270425, 38.0551027875), never the NRHP point [-102.12230198499998, 38.05502637400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.1×23.5 m block (u at -0.1°, front W), truncated-gable gym + flat stepped-parapet extensions.
2. Openings/features: even sash rows sides/ends, west double door.
3. Refinement: parapet bands, entry steps.

Heights eave 6.8 m / total 9.8 m — Eave 6.8m/total 9.8m ridge gym volume; Overture 2.95m artefact.
Gaps/inference: North stucco addition simplified/omitted. Mapillary not used.

## Judge reviews

# Independent judge — prowers/07000344

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/3/5 = 3.60
Verdict: PASS
Largest discrepancy: Stepped parapet extensions/coping and ashlar limestone generic; north stucco addition omitted. Photos not digitized, judged on text.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
