---
nrhp_ref: '95001192'
name: New Orleans and Northeastern Railroad Depot
state: mississippi
county: jones
city: Laurel
address: Maple St.
gers_id: fc626a4a-d8a2-4fb3-95f2-eafa5748d566
overture_version: 3
status: finished
held_reason: null
lon: -89.12803015
lat: 31.6923359
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001192
sculpt: sculpt.py
anchor:
  lon: -89.12803015
  lat: 31.6923359
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000acd161742f4856c060b1e1444fb13f406d4210d6354856c095336f302fb13f40c8c15bd6334856c02600ff942ab13f400751ad742d4856c0f27d71a94ab13f40acd161742f4856c060b1e1444fb13f40
  bbox:
  - -89.1282859
  - 31.692056
  - -89.1277744
  - 31.6926158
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
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001192 — New Orleans and Northeastern Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1913 one-story rectangular brick Craftsman depot, multi-hipped asphalt roof, two shed dormers west slope, overhanging eaves/beaded board/knee braces, west main facade fourteen bays with paired 2/1 sash, freight doors, observation bay window, asterisk-pattern square windows, concrete lintels/sills, east elevation similar with rectangular addition, north three asterisk windows, south two 2/1 windows.

## Match decision

Chosen GERS `fc626a4a-d8a2-4fb3-95f2-eafa5748d566` v3, score 21.8, dist 18.2 m,
area 915.6 m², sources OpenStreetMap, Microsoft ML Buildings. Corrected match: nearest/form/name convergence, score 21.8, dist 18.2m, 915.6m2, 65.8x13.9m, named 'Laurel'. Higher-score road-name candidates rejected: Scotsman General Store 268m, 320 Fifth Street 209.3m, Post Office 298.8m. Assumptive flagged.
Anchor = footprint ring vertex-mean (-89.12803015, 31.6923359), never the NRHP point
(-89.12769011199998, 31.692359117000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted 65.8×13.9 m frame (u at 60°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.8 m / total 7.6 m from nomination/photo
proportion. Held/identity flags: assumptive identity (corrected; score 21.8). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Judge reviews

# Independent judge — New Orleans and Northeastern Railroad Depot (95001192)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 4
- Features: 3
- Materials/colour: 4
- Footprint fit: 3

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
footprintProblem: assumptive

Largest discrepancy: Shed dormers, knee braces and asterisk-pattern square windows are weak, and the east addition sits beyond the main rectangle; long hip roof otherwise reads well.

## Evidence comparison

1913 one-story brick Craftsman depot, multi-hipped roof, fourteen-bay west facade, freight doors, observation bay, paired 2/1 sash; model matches bay count, observation bay, dormers, brackets and brick palette; identity assumptive (score 21.8).

## Specific fix instructions

1. Enlarge shed dormers and asterisk windows; deepen eaves with knee braces.
2. Verify identity/addition footprint; concrete lintels/sills.

## Regression / detail pass

Fourteen-bay rhythm correct and regular; detail simplification only.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
