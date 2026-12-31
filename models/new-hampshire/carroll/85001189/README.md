---
nrhp_ref: 85001189
name: Brookfield Town Hall
state: new-hampshire
county: carroll
city: Brookfield
address: NH 109
gers_id: b40a2ed7-d3e9-45e1-9f7d-3c5340e741b6
overture_version: 2
status: finished
held_reason: null
lon: -71.06701938333333
lat: 43.55987293333334
eave_height_m: 5.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001189
sculpt: sculpt.py
anchor:
  lon: -71.06701938333333
  lat: 43.55987293333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f9a5d99747c451c0720a3c41acc7454028f38fbe49c451c03c05af4caec74540d38ca08c4cc451c03f1d8f19a8c74540dadce22b4bc451c04584dacaa6c745402233bcfe49c451c0e5b7e864a9c745402236583849c451c015562aa8a8c74540f9a5d99747c451c0720a3c41acc74540
  bbox:
  - -71.0671722
  - 43.5597776
  - -71.0668697
  - 43.5600067
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: ae25bf2c-0de0-415d-93f9-b3c1233f7b59
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001189 — Brookfield Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF page 1 viewed)

Wooden frame town hall SW side Route 109, tall one-story gable main block NE gable end to road, three-story tower centre road facade half projecting, lower one-story gable rear wing (former Churchill school); granite foundation, pedimented box cornice main gable, clapboard cornerboards, shingled pediment gable and tower second story (hexagonal/sawtooth courses flared), asphalt roof, tall brick chimney SE slope; tower entry seven-panel door granite steps bulletin boards TOWN HALL sign decorative pediment, 17/17 side sash, paired semicircular arched second-story windows, open belfry segmental arches with bell, pyramidal flared roof knob/weathervane; main facade 12/12 side windows, long sides five 12/12 each, rear wing 6/6 windows. Photo 1 viewed: tower/belfry/pyramid, gable main, rear wing right.

## Match decision

assumptive identity_held reassignment: REJECTED top 47da87aa named Brookfield Town Office (different building, 25.9m); chosen b40a2ed7 named Brookfield Town House 268m2 at 44.2m, name+main/rear-wing shape convergence with Section 7. Chosen GERS `b40a2ed7-d3e9-45e1-9f7d-3c5340e741b6` v2, score 20.7,
dist 44.2 m, area 268 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.06701938333333, 43.55987293333334), never the NRHP point [-71.06718559899997, 43.56038326500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -33.4°),
   roof/tower massing per nomination (see sculpt.py comments for dimensions).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.5 m / total 15.0 m from nomination form,
stated dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 85001189 Brookfield Town Hall
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Add TOWN HALL sign board and shingled/flared tower second story
footprintProblem: unsure-match
Tall gable hall, center 3-story tower, paired arched tower windows, open belfry arches/bell and rear wing match photo.
Shingled pediment/tower courses and sign absent; belfry roof plain pyramid.
Name convergence (Brookfield Town House) after rejecting Town Office; identity still assumptive.
