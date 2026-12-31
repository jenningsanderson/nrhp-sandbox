---
nrhp_ref: '84003056'
name: Mallette, Sylvester M., Cabin
state: new-mexico
county: taos
city: Red River
address: River St. and Copper King
gers_id: 4a2baff7-0081-4200-864e-4d13d8db204c
overture_version: 4
status: finished
held_reason: null
lon: -105.40421893
lat: 36.70551365
eave_height_m: 2.1
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003056
sculpt: sculpt.py
anchor:
  lon: -105.40421893
  lat: 36.70551365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008ee49766df595ac07fd0c4854d5a42405ea516a5df595ac06ddb9cef4c5a42409ada087ade595ac0ebba01b04b5a4240b33918fbdc595ac072eec04a4f5a424083e0f1eddd595ac0182df64d505a42404df8a57ede595ac03ddbfef04e5a4240f3aca415df595ac0dd8a0e924f5a4240407562c5df595ac0439e6eea4d5a42408ee49766df595ac07fd0c4854d5a4240
  bbox:
  - -105.4042829
  - 36.7054348
  - -105.4041126
  - 36.7055757
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003056 — Mallette, Sylvester M., Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Sylvester M. (Vet) Mallette Cabin: one-story rectangular single log pen c.31ft4 front x 20ft sides, low-pitched gabled plank roof now asbestos shingles, logs >1ft diameter, double ridge poles, walls c.6.5ft at corners, centered board-and-batten east door, 2/2 double-hung windows east/north/south, shed-roofed rear additions, squared-wood chinking flanking openings. Photo viewed: 3/4 front (east) + north sides looking SW, wood pile at cabin.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `4a2baff7-0081-4200-864e-4d13d8db204c` v4, score 37.1, dist 2.9 m,
area 124.1 m², name None, evidence ['dist 2.9m'].
REASSIGNED within candidates: top candidate score90 area945.6m2 is merged town block - rejected. Chosen candidate 1 score37.1 dist2.9m area124.1m2, size consistent with 9.5x6.1m pen + shed additions.
Anchor = footprint ring vertex-mean (-105.40421893, 36.70551365), never the NRHP point
(-105.40427560999996, 36.70555758000006).
Footprint problem: shed additions merged into footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.88×11.61 m plan on footprint axes
   (u at 225.0°, front at +v), gable_u roof, eave 2.1 m / total 3.9 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 2.1 m / total 3.9 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Ashlar replaced by horizontal log courses/chinking bands; pen at documented 31x20ft inside footprint with rear shed additions stepped down; centered east door and 2/2 windows on pen faces at correct height. Remaining: shed split inferred.
