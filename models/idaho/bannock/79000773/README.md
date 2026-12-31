---
nrhp_ref: '79000773'
name: Church of the Assumption
state: idaho
county: bannock
city: Pocatello
address: 528 N. 5th Ave.
gers_id: 7c745cb6-60f2-493c-ae3a-af7441a0fdb0
overture_version: 1
status: finished
held_reason: null
lon: -112.4469495
lat: 42.8698345
eave_height_m: 7.8
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000773
sculpt: sculpt.py
anchor:
  lon: -112.4469495
  lat: 42.8698345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da3a38d89b1c5cc0cf2c0950536f4540f4fe3f4e981c5cc0eba9d557576f45407c80eecb991c5cc0ea4141295a6f454062bce6559d1c5cc0cec47421566f4540da3a38d89b1c5cc0cf2c0950536f4540
  bbox:
  - -112.447103
  - 42.86973
  - -112.446796
  - 42.869939
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 79000773 — Church of the Assumption

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Greek Orthodox church, west front square bell tower + round-arched gable front, each side four round-arched windows, doorway center north side, cylindrical roof-tower conical roof twelve small round-arched windows lighting nave, abstract stained glass, brick walls light trim, crosses. Photo: arched front with round windows, small domed tower+cross, large cylindrical drum mid-roof, side arched windows.

## Match decision

Chosen 7c745cb6 v1 score90 point-in-footprint named Assumption Greek Orthodox area268m2. Rejected a72d1d8c small adjacent block NE.
Anchor = footprint ring vertex-mean (-112.446949500, 42.869834500), never the NRHP point
(-112.44689197499997, 42.86993136500007). Overture 2026-12-16.0, GERS 7c745cb6-60f2-493c-ae3a-af7441a0fdb0 v1,
score 90.0, dist 0.0m, area 268.5m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 22.3x12.1 m frame u at 37.7° (see sculpt.py), roof/tower massing per nomination. Nave ridge along u, front -u, drum s.cyl center-east, bell tower -u.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.8 m / total 14.5 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.5, 0.3, 0.26, 1], roof [0.36, 0.34, 0.34, 1], accent [0.9, 0.86, 0.78, 1], texture brick.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 79000773

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/4/3/5 = 3.80
Verdict: PASS
Largest discrepancy: West front arched gable and bell tower simplified to pyramid roof; large front cross undersized.
footprintProblem: none — named Assumption Greek Orthodox, point-in, area 268m2

Cylindrical drum with conical roof/cross, side round-arched windows, bell tower and brick walls match photo.
