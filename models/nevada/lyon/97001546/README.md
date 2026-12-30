---
nrhp_ref: 97001546
name: Buckland Station
state: nevada
county: Lyon
city: Stagecoach
address: 7 mi. S of jct. of NV 95 and US 50
gers_id: 5e2b543f-ce39-4f48-a018-a90d9b4bcf55
overture_version: 1
status: finished
held_reason: null
lon: -119.25145303
lat: 39.2944066
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001546
sculpt: sculpt.py
anchor:
  lon: -119.25145303
  lat: 39.2944066
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000770e0aef17d05dc019ed4cfcaca5434013526d2615d05dc030719af4ada543409070b5a915d05dc081edbb7db1a543404215ede016d05dc082638511b1a54340000f56ad16d05dc094d4aeaeafa543406b60504b18d05dc029dc3c1fafa54340ff9254a618d05dc0e1230791b1a543409f3c2cd41ad05dc0ff8469ceb0a54340b7989f1b1ad05dc0f0fd0ddaaba5434029159ee117d05dc0259b06a0aca54340770e0aef17d05dc019ed4cfcaca54340
  bbox:
  - -119.2516375
  - 39.294307
  - -119.2512909
  - 39.2944814
publishable: true
footprint_problem: none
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
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001546 — Buckland Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

ca.1870 Buckland Station, 2-story rectangular wood clapboard Greek Revival main block side-gable cedar-shingle roof, 1.5-story ell + later ell east to adobe spring house (hip roof) + back porch shed, tall narrow 6/6 windows, ornate panel doors, rubble stone foundation, former full front porch removed 1950s, 2 chimneys. Photo 1: 6-bay front, weathered siding.

Heights: Eave 6.8/ridge 9.2 m: 2-story station, Photo 1 proportions.

## Match decision

cand0 score 62.1, name exact, 2.9 m, 348.5 m2 complex outline 29.9x19.3 m; u=-14deg ESE along front, main block west, ells east (+u) rear north (+v). Complex modelled main+ell only.
Chosen candidate index 0: score 62.1, dist 2.9 m, area 348.5 m2,
name 'Buckland Station', evidence ['dist 2.9m', "name-sim 1.00 'Buckland Station'"]. Anchor = footprint ring vertex-mean
(-119.25145303, 39.2944066), never the NRHP point [-119.25162283599997, 39.29429468200004].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.

## Judge reviews

# Judge — 97001546 Buckland Station

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 4/3.5/3.5/3.5/4
Final scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Front 6-bay door/window rhythm and adobe spring-house hip simplified; siding too clean/pale vs weathered clapboard
footprintProblem: none

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy.
