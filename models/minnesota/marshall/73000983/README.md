---
nrhp_ref: '73000983'
name: Larson Mill
state: minnesota
county: marshall
city: Argyle
address: CR 39 in Old Mill State Park
gers_id: 5e090fb2-026f-45a2-8e19-190105452f10
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest score 20.5'
lon: -96.57140447
lat: 48.36192757
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000983.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000983.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000983
sculpt: sculpt.py
anchor:
  lon: -96.57140447
  lat: 48.36192757
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e62730f88f2458c03b110e07532e484020dbe852922458c02dfbbf34562e4840defc2bd0932458c040b4a041542e4840d9e90775912458c0e289c514512e4840e62730f88f2458c03b110e07532e4840
  bbox:
  - -96.5715218
  - 48.3618494
  - -96.5712872
  - 48.3620058
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest score 20.5'
  sculptor_agent: mn2 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000983 — Larson Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1889 unpainted frame grist mill on Middle River, Old Mill State Park; milling room about 25 ft high, 15 ft wide, 25 ft long with gabled hand-split shingle roof; rear portion about 12 ft high where it meets front section sloping to about 7 ft at rear, flat/shed shingle roof; original machinery and 1878 Case steam engine inside; moved to present site 1897. Photo 1 viewed: view from north - long side with horizontal siding, steep shingle gable roof, X-brace plank door, double-hung windows, lower shed rear portion at left with metal stovepipe chimney at junction, small window in gable end.

## Match decision

Chosen candidate 0: score 20.5 (below 34), dist 19.5 m (nearest, <=25 m), area 143.1 m2, 15.1x9.4 m rectangle at 44 deg, Overture height 3.64 m, sources OpenStreetMap+Microsoft ML. No road-name match available (park road); identity_held/assumptive: only plausible mill building near point in park, orientation/long north side matches photo, but footprint is larger than nomination room dims (15 ft width vs 9.4 m footprint width) - likely ML footprint includes deck/overhang or is inflated. Next candidates 55.8 m and 82.6 m rejected as farther park structures. Sculpted within footprint with documented two-part massing; judge should check footprint fit (too-big).
Anchor = footprint ring vertex-mean (-96.57140447, 48.36192757), never the NRHP point [-96.57107629699999, 48.36180415500007].

## Model / stages / palette / heights

1. Massing: footprint-rooted masses at frame angle 44 deg per nomination/photos.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: cornices/bands, pediments/porch/chimneys/signage slabs as documented; lettering not modelled.

Heights eave 3.6 m / total 7.4 m from documented dimensions and photo proportion.
Palette WALL [0.62, 0.58, 0.52, 1], ROOF [0.42, 0.38, 0.34, 1], ACCENT [0.3, 0.26, 0.22, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — nomination text/photos (or MN SHPO nomination for Teien) were sufficient.

## Judge reviews

# Judge review — marshall 73000983

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 3.5/3/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint wider than documented mill rooms; assumptive match
footprintProblem: too-big

Critique: Gable mill mass, chimney, door/window readable; siding pale. Detail: lean-to/deck weak, windows regular.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
