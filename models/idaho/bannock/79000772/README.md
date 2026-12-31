---
nrhp_ref: '79000772'
name: Brady Memorial Chapel
state: idaho
county: bannock
city: Pocatello
address: Mountain View Cemetery
gers_id: 310599a3-ad79-4f6c-82d1-b95de5276b83
overture_version: 1
status: finished
held_reason: null
lon: -112.4297773
lat: 42.8554217
eave_height_m: 5.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000772.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000772.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000772
sculpt: sculpt.py
anchor:
  lon: -112.4297773
  lat: 42.8554217
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d58beb29831b5cc0fb8d1b237e6d454046787b10821b5cc0b515a0127c6d45409b96b3d27f1b5cc08f334dd87e6d454077757dd5801b5cc094bc3ac7806d4540d58beb29831b5cc0fb8d1b237e6d4540
  bbox:
  - -112.4298806
  - 42.8553489
  - -112.4296767
  - 42.8554925
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 79000772 — Brady Memorial Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Indiana stone Gothic Revival cemetery chapel, centered entry bay slightly outset corbelled Gothic archway capped finial, finials corner piers + gable ends, iron ridge cresting, circular windows gable ends, lancet side windows with buttress piers. Photo: steep gable, round gable window, side lancets, finials.

## Match decision

Chosen 310599a3 v1 score58 dist0.2m named Brady Chapel area125m2. No competing candidate within 440m.
Anchor = footprint ring vertex-mean (-112.429777300, 42.855421700), never the NRHP point
(-112.42978562599995, 42.85546773200008). Overture 2026-12-16.0, GERS 310599a3-ad79-4f6c-82d1-b95de5276b83 v1,
score 58.0, dist 0.2m, area 124.7m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 8.9x14.6 m frame u at 127.7° (see sculpt.py), roof/tower massing per nomination. Ridge along v (long axis), entry centered -u long side, gable ends +/-v.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 5.4 m / total 9.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.76, 0.7, 0.6, 1], roof [0.36, 0.34, 0.34, 1], accent [0.9, 0.86, 0.78, 1], texture ashlar.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 79000772

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Entry archway/finial and buttress piers simplified; lancets are light slabs.
footprintProblem: none — named Brady Chapel, dist 0.2m, area 125m2

Steep gable stone chapel, circular gable windows, side lancets, corner finials and ridge cresting match photo.
