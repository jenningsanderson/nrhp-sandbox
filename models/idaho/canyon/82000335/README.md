---
nrhp_ref: '82000335'
name: Steunenberg, A. K., House
state: idaho
county: canyon
city: Caldwell
address: 409 N. Kimball
gers_id: 20de0e35-eae6-4e73-8983-7e6e502a8efe
overture_version: 2
status: finished
held_reason: null
footprintProblem: none
identity_confidence: high
lon: -116.683986531
lat: 43.669254956
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000335
sculpt: sculpt.py
anchor:
  lon: -116.683986531
  lat: 43.669254956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000012eedf06c62b5dc07efa74e1acd54540d62eb7c5c62b5dc08341e3d3add5454094e06822c72b5dc0b30d373badd545403b394371c72b5dc078dbe09fadd5454035796fb1c72b5dc036902e36add545409a27d714c82b5dc00091d9b4add54540b1d93631c92b5dc02bba9ae1abd54540a6907582c72b5dc0850bd4bda9d54540c9f08e42c82b5dc056e99381a8d5454012a9c4d0c52b5dc09ab67f65a5d545400615b078c52b5dc02e2e9ff6a5d54540e9fea0e4c42b5dc05ecce039a5d54540375a69adc32b5dc0990c6c3aa7d545404233993bc42b5dc098f2c6eea7d545406c6d2b07c42b5dc07a072e45a8d54540a69311bcc62b5dc0848fd2b6abd5454012eedf06c62b5dc07efa74e1acd54540
  bbox:
  - -116.6841548
  - 43.6691048
  - -116.6838182
  - 43.6693673
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000335 — Steunenberg, A. K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

two-story Georgian Revival monumental pedimented porticos two streets corner lot, full two-story cross-gabled large pedimented gables three directions, two-story round tower right front corner balustrade circular top, open colonnaded two-story porch tower to bay left side, Tuscan porticos plain entablature scroll modillions, shaped shingle gables oxeye front/right sash left, tower plain sash first floor geometric pane panels, entrance right of center, two-story three-sided bay left of entrance, narrow clapboards, rear additions. Photo view from south.

## Match decision

nearest complex outline dist8.6m score31.4 area358m2 30.7x18.3m fits large corner house + porticos; rejected SE neighbors.
Anchor = footprint ring vertex-mean (-116.683986531, 43.669254956), never the NRHP point
(-116.68393025999995, 43.669031647000054). Overture 2026-12-16.0, GERS 20de0e35-eae6-4e73-8983-7e6e502a8efe v2,
score 31.4, dist 8.6m, area 357.9m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -41deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 7.4 m / total 11.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.92, 0.89, 0.82, 1], roof [0.3, 0.27, 0.24, 1], accent [0.10, 0.14, 0.18, 1], texture wood.
Gaps: rear additions/enclosed portico simplified; tower balustrade as rail ring approximated by band. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Solid two-story portico blocks removed front and side: open columns, entablature/pediment and mid-height balcony slabs, facade visible behind; round tower umbrella cone replaced by flat top with balustrade (balusters + segmented top rail); side gable oxeye added. footprintProblem: none. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.0/3.0/3.0/4.0/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Solid two-story portico blocks occlude the facade behind thin columns and the round tower has an umbrella cap instead of a balustrade
footprintProblem: none

Final scores: 3.5/3.0/3.5/4.0/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Facade sash are short horizontal slits rather than tall grouped windows and side/rear walls are largely blank
footprintProblem: none
