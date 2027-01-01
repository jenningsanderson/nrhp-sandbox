---
nrhp_ref: '84003518'
name: Windy Run Grade School
state: west-virginia
county: braxton
city: Telsa
address: Jct. of CR 38 and CR 19/48
gers_id: f5af5057-61ea-48d5-99f8-9514b8cebe2e
overture_version: 4
status: finished
held_reason: null
lon: -80.723860525
lat: 38.599181025
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003518
anchor:
  lon: -80.723860525
  lat: 38.599181025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cacbf511532e54c0a4eb7882b34c434087d62f7d542e54c04bba1c65b34c4340e1c27064542e54c064366d6bb04c43405958cbf8522e54c029a8f287b04c4340cacbf511532e54c0a4eb7882b34c4340
  bbox:
  - -80.7239068
  - 38.5991339
  - -80.7238142
  - 38.5992282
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003518 — Windy Run Grade School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

1889 one-room school, 24 ft wide x 28 ft deep, white frame, 5-inch weatherboard, standing-seam metal gable roof, side walls 3 bays each, three broad 6/6 double-hung windows per side, plain mouldings/corner/frieze boards, transom front door under single-bay gabled porch, central stove chimney. Photo viewed: small white gabled school in meadow.

## Match decision

Top score 90 point-in-footprint, 75.9 m2, 7.6x10.1 m frame vs documented 7.3x8.5 m - converges (porch included). Accepted.
Anchor = footprint ring vertex-mean (-80.723860525, 38.599181025),
never the NRHP point [-80.72386803499995, 38.599211928000045]. Footprint 75.9 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.0 m. Eave 3.6/total 6.0 from one tall classroom story+gable; Overture height 1.0 implausible, not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 3.30, re-judge pending, status held): porch rebuilt open (floor, 4 posts, gabled roof, transom door visible in front-view render; solid cheeks removed), unevidenced front-flanking and rear windows removed, three equal broad split-sash side windows per side, corner boards, frieze band, standing-seam roof lines, dark stove chimney.
