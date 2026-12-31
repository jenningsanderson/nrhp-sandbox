---
nrhp_ref: 97000371
name: Hanover Town Library
state: new-hampshire
county: grafton
city: Hanover
address: 130 Etna Rd.
gers_id: 4a5bd5fc-d2f4-4b09-9e87-7f8bcec02e42
overture_version: 1
status: finished
lon: -72.2178458
lat: 43.694775316666664
eave_height_m: 4.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000371
sculpt: sculpt.py
anchor:
  lon: -72.2178458
  lat: 43.694775316666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d25048d7f10d52c01adb6b41efd845404ecbb4a2f20d52c045bc75feedd845409d853dedf00d52c046dc52bdebd84540afb14b54ef0d52c01b99ec44eed84540311702caf00d52c08b620333f0d84540a2708797f10d52c0f70489edeed84540d25048d7f10d52c01adb6b41efd84540
  bbox:
  - -72.2179343
  - 43.6946942
  - -72.2177325
  - 43.6948303
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b5b585b5-04b2-4c04-8803-db805926b8d6
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000371 — Hanover Town Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos 1–3 viewed)

1905 Colonial Revival single-story brick library (Etna Library), stated
33'-10" × 27'-10", 12 ft stretcher-bond walls, granite foundation
facing/lintels/sills, 12/10-pitch slate hip roof, paired tall narrow
double-hung windows with wide center mullion + fixed pane above, recessed
front door with sidelights, 5'-6" × 9'-0" classical wood portico with Tuscan
columns on granite bases (entablature lettering not modelled), rear
10'-6" × 5'-6" vault extension with rear door, brick chimney. Photo 1
east/front, Photo 2 south/left, Photo 3 rear. Text+photos; Mapillary not used.

## Match decision

Confident. Chosen GERS `4a5bd5fc-d2f4-4b09-9e87-7f8bcec02e42` v1, score 129.1,
dist 0.0 m point-in-footprint, footprint name "Etna Library", area 121.8 m²,
OpenStreetMap; margin over next candidate (9.2). Outline L: main
u -5.82..5.85 × v -7.01..2.68 plus rear vault strip v 2.68..4.33 on the SW
half — vault strip wider than the stated vault and overall outline ~1.3 m
oversize vs stated dims, flagged; portico modelled inside the footprint front
strip, front facing SE (caption "East (front)"). Anchor = footprint ring
vertex-mean (-72.2178458, 43.694775316666664), never the NRHP point
(-72.217762997, 43.694772371).

## Model / stages / palette / heights

1. Massing: main brick block u -5.82..5.85 × v -5.35..2.68 (ANG 47.4°, front
   at v=-7.01), steep slate hip, rear vault extension with lower hip, portico
   entablature/deck in front strip.
2. Openings/features: paired windows front/sides/rear, center door +
   sidelights, vault rear door/window.
3. Refinement: granite foundation band/lintels/sills, belt course, cornice,
   Tuscan columns on granite bases + steps, brick chimney, round SW vent,
   basement windows.

Palette: dark red brick, blue-grey slate, pale granite/wood trim.
Heights: eave 4.3 m (12 ft walls on exposed granite) / total 8.6 m (stated
12/10 hip pitch, photo-checked); vault 3.4/5.0 m.

## Judge reviews

# Judge review — 97000371 Hanover Town Library
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Outline/vault strip are oversize versus stated 33-10x27-10ft and 10-6x5-6ft vault; shrink vault.
footprintProblem: too-big
Single-story brick hip-roof library, classical portico and rear vault match photos.
Paired tall windows with wide mullions, sidelit recessed door and rear paired window are correct.
Granite foundation/lintels/sills, Tuscan columns on granite bases and brick chimney are present.
Exact-name Etna Library footprint is confident but about 1.3m oversize.
