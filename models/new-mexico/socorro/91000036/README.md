---
nrhp_ref: '91000036'
name: Baca, A. B., House
state: new-mexico
county: socorro
city: Socorro
address: 201 School of Mines Rd.
gers_id: 73cb4cd1-82c0-4555-9baf-4766a163ba74
overture_version: 4
status: finished
held_reason: null
lon: -106.8944628
lat: 34.0585148
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000036
sculpt: sculpt.py
anchor:
  lon: -106.8944628
  lat: 34.0585148
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dfc14f1c40b95ac0a3682fec7a074140c946d6d03cb95ac0a99b30067b0741404ce0d6dd3cb95ac0d1da238a7f07414021f994ad3fb95ac01ea67d737f074140a47b8ca83fb95ac0073cd5c67d074140e5dd472440b95ac0b43d7ac37d074140dfc14f1c40b95ac0a3682fec7a074140
  bbox:
  - -106.8945399
  - 34.0584388
  - -106.8943369
  - 34.0585797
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
  sculptor_agent: c80f346c-8986-487f-ad87-e1f966cfc900
  judge_agent: 547c79f2-ccb1-4656-a9e3-9ce4c2df359e
  fix_agent: 95e9bc11-7277-4fc7-a1fa-13de9f8ee476
  rejudge_agent: f0c75052-9aca-49ba-9ed2-eee276d53940
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000036 — Baca, A. B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Section 7 + photo east/north viewed. One-story rectangular adobe white emborregado plaster smooth border, green metal hip roof topped gable, hip dormer centre each facade, front porch three square posts lattice balustrade spindle frieze under main roof more than half main facade, large 1/1 windows, stone wall street, north small flat white trailer-apartment WWII, rear porch room pre-1920, two rear corner additions.

## Match decision

Top candidate unnamed 267.6m2 dist11.5m south of point accepted; candidate 1 north is trailer-apartment described in text, rejected. Flagged assumptive nearest.
Chosen GERS `73cb4cd1-82c0-4555-9baf-4766a163ba74` v4, area 267.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-106.89446280, 34.05851480), never the NRHP point (-106.89439371799995, 34.05869400600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.5×15.2 m frame (u at 1.1°, front E), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: documented features (porch/veranda, parapet, towers, chimneys, dormers, signs as bands) and palette; lettering not modelled.

Heights eave 3.9 m / total 6.6 m from nomination form and photo proportion.
Gaps/inference: Emborregado texture simplified stucco. Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos or labelled substitutes were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5 fix below awaits independent re-judge. No scores claimed in this README.

## Stage 5 fix

One hip dormer centred on each of the four facades (not three on the east), hip roof topped by a small ridge gable, front porch over more than half the east facade with three square posts, lattice balustrade and spindle frieze, large dark 1/1 windows regular on wall planes, and the street stone wall. Remaining: emborregado texture simplified to stucco, trailer-apartment correctly excluded, rear additions simplified.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified and candidate identical to stage-5. FOOTPRINTS/anchor/GERS unchanged. Wall material carries explicit `baseColorFactor` in the documented wall colour over a near-white pattern texture, so texture-blind renderers show the evidence colour rather than default beige; all other materials carry explicit baseColorFactor. Held awaiting independent re-judge; no scores claimed.
