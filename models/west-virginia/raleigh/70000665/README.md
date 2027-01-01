---
nrhp_ref: '70000665'
name: Wildwood
state: west-virginia
county: raleigh
city: Beckley
address: 117 Laurel Ter.
gers_id: 7d7bb783-e377-45a4-9ec4-58ef0319ce28
overture_version: 4
status: finished
held_reason: null
lon: -81.186537975
lat: 37.7709301
eave_height_m: 5.9
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000665.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000665.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000665
anchor:
  lon: -81.186537975
  lat: 37.7709301
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f618f6c5ef4b54c01785b8cdafe242404f16084cf14b54c0ac5e341aafe2424014a232b4f04b54c06d7b16dfabe24240f144b52def4b54c0d7a19a92ace24240f618f6c5ef4b54c01785b8cdafe24240
  bbox:
  - -81.1866026
  - 37.7708701
  - -81.1864733
  - 37.7709901
publishable: true
footprint_problem: assumptive
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000665 — Wildwood

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Wildwood: 1835-36 double log cabin 4 rooms two up/two down centre hall, remodelled 1874: two rear rooms dining/kitchen with loft, white clapboard outside (later aluminium), front porch added at remodelling, fireplace each of 4 rooms, pine sheathing. Photo viewed: white 2-story house, front porch across centre/right, gable roof, tall windows.

## Match decision

Top score 39.3 dist 0.7 m, 96.8 m2, 8.6x11.4 m frame - house-sized, margin 13 over 205 m2 candidate north. Accepted provisional (low margin).
Anchor = footprint ring vertex-mean (-81.186537975, 37.7709301),
never the NRHP point [-81.18660103899998, 37.77094539600006]. Footprint 96.8 m2,
dist 0.7 m, score 39.3, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.9 m, total 8.4 m. Eave 5.9/total 8.4 from 2 stories+gable/photo; Overture height 4.62 not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Porch rebuilt as sloped shed-roof volume across centre/right (photo extent, within core width) with deck, fascia beam, readable 0.14 m columns and rails, replacing flat slab on hairline columns. End chimneys (fireplace each room) capped at 8.75 m, just above 8.4 m ridge, TOTAL updated to match. Rear-loft gable-end window added with position labelled inferred (loft documented, opening not).

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.
