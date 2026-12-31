---
nrhp_ref: '82002510'
name: Strahorn, Carrie Adell, Memorial Library
state: idaho
county: canyon
city: Caldwell
address: College of Idaho
gers_id: c4555047-8f28-4e60-ba3d-0ae5324c21f8
overture_version: 3
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.676800856
lat: 43.652834344
eave_height_m: 8.6
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002510
sculpt: sculpt.py
anchor:
  lon: -116.676800856
  lat: 43.652834344
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000004236dabb502b5dc0f1b50cdd91d34540ca445bdf512b5dc0387c77d091d345402448a5d8512b5dc086d73f9990d345409affa1aa532b5dc092e11d8590d34540298c7791532b5dc0a730a5e48bd34540493030864d2b5dc07d9752978cd34540b5b574bb4d2b5dc09e7532dd90d34540cb7b41b04f2b5dc0c293cca090d345407278f7b64f2b5dc01530cbe891d345404236dabb502b5dc0f1b50cdd91d34540
  bbox:
  - -116.6769816
  - 43.6527067
  - -116.6766067
  - 43.6528903
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002510 — Strahorn, Carrie Adell, Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

tall one-story on raised basement late neoclassicism, buff coursed ashlar Boise sandstone, north facade three vertical bays central outset entry/hall tall multi-paned round-arched window fanlight outset keystone, two Tuscan columns plain lintel inscription, basement entrance three stairways sunken plaza, flanking identical three-bay wings aluminum windows, attic inset panels shallow parapet molded cornice medallions watertable basement foundation, west/east identical three bays, rear shallow parapet sixteen narrow main windows vents two entrances. Photo view from northeast.

## Match decision

point-in named Strahorn Hall outline score90 area483m2 29.9x19.3m.
Anchor = footprint ring vertex-mean (-116.676800856, 43.652834344), never the NRHP point
(-116.67694665299996, 43.65280457400007). Overture 2026-12-16.0, GERS c4555047-8f28-4e60-ba3d-0ae5324c21f8 v3,
score 90.0, dist 0.0m, area 482.9m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -175deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 8.6 m / total 8.9 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.76, 0.64, 0.46, 1], roof [0.36, 0.33, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture stone.
Gaps: inscription lettering not modelled; rear 16 windows shown as documented count. Mapillary not used — nomination text/photos were sufficient.

## Judge reviews

Scores: 4.0/4.0/3.5/3.5/4.5 = 3.90
Verdict: PASS
Largest discrepancy: Dark flat roof slab and full-footprint plinth, with medallions, inscription and sunken-plaza stairs missing
footprintProblem: none
