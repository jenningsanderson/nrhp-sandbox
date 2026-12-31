---
nrhp_ref: '88000507'
name: Perrault, George O., House
state: new-mexico
county: grant
city: Sherman
address: E of NM 61 1.7 mi. N of Mimbres Hot Springs Canyon Rd.
gers_id: e408019b-2ad4-41e4-a66a-82122a87df98
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.88784893
lat: 32.74710329
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000507
sculpt: sculpt.py
anchor:
  lon: -107.88784893
  lat: 32.74710329
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000083989537d1f85ac0f5f983dca05f4040d046ae9bd2f85ac0e8fdda55a35f404070b1a206d3f85ac077d267aca25f4040164cfc51d4f85ac09a2c49f9a45f404099c8bbd9d5f85ac0a123038aa25f404041029024d2f85ac04bae62f19b5f40404824c09fd0f85ac05cf9765c9e5f4040ada179a5d1f85ac07391312da05f404083989537d1f85ac0f5f983dca05f4040
  bbox:
  - -107.8880524
  - 32.7469465
  - -107.8877334
  - 32.7472221
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000507 — Perrault, George O., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Perrault compound: courtyard approx 60x70ft formed by historic adobe walls, two-story section ca30x20ft stuccoed adobe corrugated gable roof with wall dormers 2/2 windows single door exterior metal stair rear, L-shaped one-story unstuccoed adobe section ca10ft courtyard walls corrugated shed roofs 3 single + 1 double doors, 1940s barn west (flagged, simplified). Photos 54-55 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `e408019b-2ad4-41e4-a66a-82122a87df98` v4, score 90.0, dist 0.0 m,
area 400.2 m², sources Microsoft ML Buildings, Overture name None.
Point-in-footprint score 90; 400m2 footprint is the compound/courtyard mass, model main two-story + L wings around courtyard, flagged complex.
Anchor = footprint ring vertex-mean (-107.88784893, 32.74710329), never the NRHP point
(-107.88799611199994, 32.74717524400006).
Footprint problem: compound footprint; courtyard/wings approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×18 m main block on footprint axes
   (u at 135°, front at +v), roof flat, plus documented wings where present.
2. Openings/features: 4 front bays, 3 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.4 m / total 6.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Courtyard opened: removed solid roofed block; L-shaped one-storey unstuccoed wings with shed roofs and courtyard doors, front courtyard wall with gate only, two-storey section with gable, wall dormers, porch, and stepped exterior stair with rail.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Courtyard enlarged toward 60x70 ft by narrowing/shallowing wings and shifting two-storey section east; wings re-toned pale unstuccoed adobe with fascia'd shed roofs; gate widened.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
