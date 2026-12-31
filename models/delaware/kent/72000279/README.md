---
nrhp_ref: '72000279'
name: Governor's House
state: delaware
county: kent
city: Dover
address: Kings Hwy.
gers_id: b58f40b3-b788-4124-b394-37bd696555a8
overture_version: 2
status: finished
lon: -75.52307682
lat: 39.161344830000004
eave_height_m: 7.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000279
anchor:
  lon: -75.52307682
  lat: 39.161344830000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000027ac432479e152c0d93741e5a9944340af58688c7be152c026e9f582aa9443401a23c8f77be152c069465046a6944340d30039bc7be152c03a94a12aa6944340d31742ce7be152c0ff959526a59443406e4100ba79e152c07c5b559ba49443405ded17a279e152c0b18284cda5944340630f481d78e152c028716770a5944340528d4de177e152c09896a2a6a794434027f15e5a79e152c027adaef9a794434027ac432479e152c0d93741e5a9944340
  bbox:
  - -75.5231914
  - 39.1612734
  - -75.5229419
  - 39.1614536
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: f90b8faf-38c8-410f-81cb-2cd05c0abb90
  judge_agent: f362d1f6-06de-473e-bec6-497970d28e1f
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000279 — Governor's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1-12 viewed (exterior north facade, west gable, south facade/portico; rest interiors/captions). Sec.7: 'two full stories, attic, and high basement', north and south faces Flemish bond with belt course and moulded watertable, north principal facade cut-stone flat arches, north door semicircular fanlight, hall along west wall between north and south doorways, supplemented with rear wing, Greek-Revival portico and masonry terraces; south portico a twentieth-century addition. Photos: brick main block, shuttered sash, steep gable roof, two-story columned south portico, east rear wing with two-level porches, small west terrace portico.

MATCH: Top candidate chosen: exact Overture name 'Woodburn: Governor's House' (Woodburn is the 20th-century designation in the nomination), score 48, dist 11.5 m, area 284.4 m2. Footprint reads as main block (north/west edges) + deep south portico/terrace strip + east rear wing; main-block depth in the footprint is generous vs the west-gable photo, so the portico strip is modelled open (columns) rather than as solid mass. Anchor unverified.

Identity confidence: confident (name match). Chosen GERS b58f40b3-b788-4124-b394-37bd696555a8 v2,
score 48.0, dist 11.5 m, area 284.4 m2,
Overture height 6.490545749664307, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Woodburn: Governor's House",
evidence ['dist 11.5m', "name-sim 0.78 'Woodburn: Governor's House'"]. NRHP point [-75.52327440699997, 39.16151415400003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.52307682, 39.161344830000004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.4 m, total 11.4 m. Main eave 7.4/ridge 11.4 m (two full stories, attic, high basement; Photos north/west/south proportions); east wing eave 6.1/ridge 8.7 m. Overture height 6.49 m is below main ridge, not used as total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

5. Stage-5 fix (judge HELD 3.2): main block shallowed from 14.5 m to 11.0 m deep, anchored on the south portico wall; footprint strip north of the north facade is now an open masonry terrace deck with a small entrance porch, not solid mass, steepening the roof toward the west-gable photo. Chimneys moved to the new ridge, south bays regularised to mirror the north rhythm with the door on the hall axis aligned to the north door. Render checked: portico/terrace separated from main block, bays regular, no added complexity without evidence.

## Judge reviews

# Judge review — 72000279 Governor's House (KJ6, independent, did not sculpt)

Final scores: 2.5/3.5/3.5/4.0/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Main block is modelled ~14.5 m deep (merged footprint taken literally), giving an oversized roof volume versus the west-gable/north-facade photos.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: North four-bay facade with off-centre arched-fanlight door, belt course, watertable, two-story Greek-Revival south portico, east wing with two-level porches, west terrace portico and chimneys are all present and regular; brick material is right (render ignores wall texture). But main-block depth/roof mass dominate incorrectly, the south elevation crowds a door between four windows, and the portico/terrace strip is absorbed into that depth rather than separated from a shallower main block.
Identity: Confident — exact Overture name 'Woodburn: Governor's House', 11.5 m; identity is right, footprint decomposition is the problem. Regularity check: north/west bays regular; silhouette (steep gable, portico) present but proportions distorted by depth.

## Re-judge stage 5 (KR4, independent, did not sculpt/fix)
Re-judge scores: 3.5/3.5/4.0/4.0/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Merged-footprint decomposition remains inferred — 11.0 m main block plus deep open north terrace is plausible but not documented, and east-wing proportions are approximate.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Stage-5 fix verified in candidate (=stage-5.gltf) render vs stage-3 and Photos (north facade, west gable, south portico): main block shallowed from ~14.5 m to 11.0 m, roof steepened toward the west-gable photo, north strip now open terrace deck with small entrance porch rather than solid mass, chimneys on the new ridge, south bays regularised with door on the hall axis aligned to the north door. No regression: north four-bay rhythm with off-centre arched-fanlight door, belt course/watertable, two-story Greek-Revival south portico, east wing two-level porches and west terrace portico all retained and regular; brick palette/texture correct (render ignores wall texture). Identity confident: exact Overture name 'Woodburn: Governor's House'. Pass bar met (mean 3.6, none <3, footprint 3.0) despite the merged footprint.
