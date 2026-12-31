---
nrhp_ref: '78001045'
name: Trinity Episcopal Church
state: idaho
county: bannock
city: Pocatello
address: 248 N. Arthur St.
gers_id: d5982d5d-1218-4494-b1cd-222f296dff33
overture_version: 2
status: finished
held_reason: null
lon: -112.452949108
lat: 42.862996442
eave_height_m: 7.4
total_height_m: 28.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001045
sculpt: sculpt.py
anchor:
  lon: -112.452949108
  lat: 42.862996442
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e31d3b03fe1c5cc0928daca1796e454024d97e8dff1c5cc0b17e7dbe776e45404828c7aefe1c5cc0c4c19437766e4540ee4c5766001d5cc0834e081d746e4540666ce866ff1c5cc00dae145d726e45409c5a6c49fd1c5cc0eea29ef4746e45407f47f9eefb1c5cc096911f96726e4540f29881caf81c5cc0b7e5c86f766e4540448b6ce7fb1c5cc04fac53e57b6e45407f5b66c7fc1c5cc032f504d37a6e4540af5b04c6fa1c5cc0f3b5c24f776e4540afcb95e6fb1c5cc09ae6c2ed756e4540e31d3b03fe1c5cc0928daca1796e4540
  bbox:
  - -112.4531494
  - 42.8628651
  - -112.452685
  - 42.863156
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 78001045 — Trinity Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Stone Gothic parish church, L-shaped plan, 92ft clapboard bell tower with spire (28.0m total), tower rises from two buttress-like piers framing stained-glass window, dormers trefoil stained glass (triangular dormers in photo), stick ornament wing gable, lancets, altar window. Photo: tower right, nave center with triangular dormers, wing left.

## Match decision

Chosen d5982d5d v2 score90 point-in-footprint area506m2 L outline; model nave+wing+tower inset in L, not full rect. Rejected 0834b95f large neighbor.
Anchor = footprint ring vertex-mean (-112.452949108, 42.862996442), never the NRHP point
(-112.45303464099999, 42.86300959000005). Overture 2026-12-16.0, GERS d5982d5d-1218-4494-b1cd-222f296dff33 v2,
score 90.0, dist 0.0m, area 505.8m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 34.2x24.9 m frame u at 39.7° (see sculpt.py), roof/tower massing per nomination. Nave along u, tower +u end, wing -u/+v; spire + cross.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.4 m / total 28.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.57, 0.51, 0.45, 1], roof [0.36, 0.32, 0.3, 1], accent [0.9, 0.86, 0.78, 1], texture ashlar.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 78001045

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Triangular trefoil dormers and buttress-pier tower base are tiny/weak.
footprintProblem: none — point-in L outline, area 506m2, nave/wing/tower inset

L-plan stone church, tall spire with cross, lancets and wing match photo.
