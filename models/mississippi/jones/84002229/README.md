---
nrhp_ref: '84002229'
name: Amos Deason House
state: mississippi
county: jones
city: Ellisville
address: 410 N. Deason St.
gers_id: 58d3bfcc-16b0-4919-b87f-1ba49a290b01
overture_version: 2
status: finished
held_reason: null
lon: -89.19700916
lat: 31.6095769
eave_height_m: 4.9
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002229
sculpt: sculpt.py
anchor:
  lon: -89.19700916
  lat: 31.6095769
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000aab69be09b4c56c0d415c7dc109c3f401be20e8a9c4c56c05798bed7109c3f403324dd859c4c56c037c64e78099c3f40d38b35b79d4c56c0664aeb6f099c3f40154db1b49d4c56c0f16db026059c3f40c9d57e219a4c56c039622d3e059c3f40a572c9279a4c56c0039a63d4109c3f40b767f1bd9a4c56c0b09b08d1109c3f4069caa9f89a4c56c00f14d3e0119c3f4087f7c19e9b4c56c0c71f56c9119c3f40aab69be09b4c56c0d415c7dc109c3f40
  bbox:
  - -89.1971262
  - 31.6094536
  - -89.1969074
  - 31.6096478
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002229 — Amos Deason House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story frame Greek Revival, brick pier/infill foundation, hipped roof with central brick chimney, rusticated/notched wood siding resembling stone, full-width recessed gallery breaking forward centre into semi-octagonal bay under smaller hipped roof, molded entablature/cornice, chamfered posts/railing, semi-octagonal entrance vestibule with double-leaf doors/sidelights/panels, five-bay north facade, recessed end bays with side entrances, 9/6 sash, rear board-and-batten, late-19th-c. three-room gabled rear addition.

## Match decision

Chosen GERS `58d3bfcc-16b0-4919-b87f-1ba49a290b01` v2, score 105.2, dist 0.0 m,
area 330.3 m², sources OpenStreetMap, Microsoft ML Buildings. Score 105.2 point-in-footprint, named 'Amos Deason Home', 330.3m2, 21.5x20.6m.
Anchor = footprint ring vertex-mean (-89.19700916, 31.6095769), never the NRHP point
(-89.19699429099995, 31.609468700000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.6×21.5 m frame (u at 0°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.9 m / total 8.2 m from nomination/photo
proportion. Held/identity flags: none beyond unjudged. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Judge reviews

# Independent judge — Deason, Amos, House (84002229)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 4
- Features: 3
- Materials/colour: 4
- Footprint fit: 4

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
footprintProblem: none

Largest discrepancy: Semi-octagonal vestibule is a tall round-ish cylinder under a cone, where photos show a faceted bay breaking the gallery forward under a smaller hipped roof; rusticated siding does not read.

## Evidence comparison

One-story frame Greek Revival, hipped roof, central chimney, recessed full gallery, five-bay facade, 9/6 sash, rear gabled addition; model matches massing, gallery posts/rail, chimney, addition and palette, footprint strong.

## Specific fix instructions

1. Facet the vestibule to a true semi-octagon with hipped cap aligned to gallery roof.
2. Add entablature/cornice and chamfered posts; side entrances in recessed end bays.

## Regression / detail pass

Bay rhythm correct; vestibule shape is the only notable detail slip.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
