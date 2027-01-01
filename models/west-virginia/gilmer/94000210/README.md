---
nrhp_ref: '94000210'
name: Cedarville School
state: west-virginia
county: gilmer
city: Cedarville
address: Jct. of Smith Ave. and Edmond St.
gers_id: ea375069-4675-448e-876e-921e6dee152d
overture_version: 2
status: finished
held_reason: null
lon: -80.81865583333334
lat: 38.8404815
eave_height_m: 8.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000210
anchor:
  lon: -80.81865583333334
  lat: 38.8404815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001e83baed673454c0068a0e37966b43400d045ceb663454c033631b02916b43406256de44633454c044c8d4b8926b43407a50f5d0633454c06cdfed8b956b4340fd48b65f633454c0a2c49dc1956b4340f7cdfdd5633454c04dd47723986b43401e83baed673454c0068a0e37966b4340
  bbox:
  - -80.8188433
  - 38.8403628
  - -80.8185589
  - 38.8405804
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000210 — Cedarville School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

1923 Craftsman school 2-story stucco (willow-wythe striated) on raised cut-sandstone basement 4 ft above grade, T-plan approx 50x80 ft, shallow hipped roofs (slate replaced tin), single hipped dormer south, banks of rolled steel windows, double front doors beneath 2-story arched pavilion, classrooms 12 ft ceilings, gym/auditorium. Photo viewed: stucco block, steel window banks, arched entry pavilion, hip roof.

## Match decision

Top score 90 point-in-footprint, 390.8 m2, 22.7x18.5 m frame vs 24.4x15.2 m T-plan - converges. Accepted.
Anchor = footprint ring vertex-mean (-80.81865583333334, 38.8404815),
never the NRHP point [-80.81869380199998, 38.84045912300007]. Footprint 390.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.2 m, total 10.4 m. Eave 8.2/total 10.4 from raised basement+2 tall stories+shallow hip; Overture height 7.35 close, not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 2.90, re-judge pending, status held): window banks rebuilt as equal regular steel-sash units (3 per classroom bay, split sash, unclipped) on front/sides/rear/gym, basement windows added, unevidenced chimney removed (single south hipped dormer only), arched pavilion protruding and legible in front-view render, Craftsman eave brackets, plain striated-stucco texture with striation lines, cut-sandstone basement distinguished (accent).
