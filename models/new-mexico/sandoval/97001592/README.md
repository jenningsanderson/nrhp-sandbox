---
nrhp_ref: '97001592'
name: Santo Domingo Indian Trading Post
state: new-mexico
county: sandoval
city: Domingo
address: Rt. 66 crossing of AT&SF RR tracks at Domingo
gers_id: 80672bc9-2812-4137-b1e5-b8aa992f8902
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.320939025
lat: 35.511504725
eave_height_m: 7.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001592
sculpt: sculpt.py
anchor:
  lon: -106.320939025
  lat: 35.511504725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008948a8748b945ac049bbd1c77cc141408388d4b48b945ac03b26416e75c14140de38ce1289945ac05f44db3175c14140ae580dd388945ac0d819958a7cc141408948a8748b945ac049bbd1c77cc14140
  bbox:
  - -106.321027
  - 35.511389
  - -106.3208511
  - 35.5116205
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001592 — Santo Domingo Indian Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1922 two-story northern trading-post building, stucco over adobe, corrugated-metal roof hipped at rear/pitched at front with broad gable and mixtilinear Mission Revival parapet, sign across facade, second-floor 1/1 windows, louvered gable ventilators, symmetrical first facade, large commercial windows recessed to center door, one-story shed portal on stucco posts, adjoining one-story warehouse/residence to south.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `80672bc9-2812-4137-b1e5-b8aa992f8902` v3, score 59.0, dist 6.0 m, area 369.0 m², Overture name 'Santo Domingo Indian Trading Post', sources OpenStreetMap, Microsoft ML Buildings.

Exact name, score 59.0, 6.0 m; single footprint contains three adjoining buildings, modelled as northern two-story block plus southern one-story range.

Anchor = primary footprint ring vertex-mean (-106.320939025, 35.511504725), never the NRHP point
(-106.32108438599994, 35.511431333000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at -93° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 7.4 m / total 9.4 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Mission parapet/broad gable and facade sign absent; hip roofs and floating rear window panels are artifacts.

Stage-5 changes: hip roof replaced by broad front gable; mixtilinear Mission parapet stepped across facade; facade sign panel with letter bars; louvered gable ventilators; thick stucco portal posts; floating rear window panels removed (rear windows split by mass height). FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Mission parapet raised with trim caps and central step, facade sign rebuilt large with thick pale letter bars, louvered gable ventilators enlarged, shed portal posts/beam projected, warehouse/residence subdivision made legible with its own parapet, doors and windows. Merged three-building footprint remains; trading post is the legible two-storey portion. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: merged three-building complex. Warehouse/residence subdivision approximate; sign lettering not modelled.

## Judge reviews

None yet — awaiting independent judge.
