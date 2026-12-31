---
nrhp_ref: 73000166
name: Stark, Gen. John, House
state: new-hampshire
county: hillsborough
city: Manchester
address: 2000 Elm St.
gers_id: 8c8713f6-4995-4c6b-a89a-1120a3b0f90f
overture_version: 2
status: finished
lon: -71.466227583
lat: 43.008523433
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000166
sculpt: sculpt.py
anchor:
  lon: -71.466227583
  lat: 43.008523433
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000639b5434d6dd51c072fbe593158145405e297057d4dd51c0efd412e1158145404027ce9bd4dd51c0ff8fb86c19814540fc6ab356d9dd51c01df11aaa18814540f01bba34d9dd51c06b949ae2168145406fea4d56d6dd51c0d0590b5817814540639b5434d6dd51c072fbe59315814540
  bbox:
  - -71.4663903
  - 43.008471
  - -71.4660853
  - 43.0085884
publishable: true
held_reason: null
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000166 — Stark, Gen. John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 4/4/3/2/4 = 3.40 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Small 1-story frame gable-roof center-chimney clapboard house, 1-story wing from NW rear corner giving L plan (ell extended 1937-38 meeting room), main 5 bays wide 2 deep center door, 2nd floor bedrooms in roof. Photo gable end + long ell viewed: steep dark gable roof, large center chimney, white-trim sash, ell lower ridge.

## Match decision

confident: score35.7 dist4.3 margin29.3 class house, L-plan footprint matches main+ell; other candidates 33m+. Chosen GERS `8c8713f6-4995-4c6b-a89a-1120a3b0f90f` v2, score 35.7,
dist 4.3 m, area 196.4 m². Anchor = footprint ring vertex-mean
(-71.466227583, 43.008523433), never the NRHP point [-71.46621771999997, 43.00843485200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (frame u at 6°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, steps, finials/clocks as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Wall colour corrected brown -> pale/white clapboard with white trim and dark sash; centre chimney brick-grey against pale walls; stone foundation, white eaves cornice, front shutters added. Five-bay regularity and L-plan unchanged.

Heights eave 4.2 m / total 7.0 m from nomination
form/story count and photo proportion (documented tower heights where stated).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 73000166 Stark, Gen. John, House
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 4/4/3/2/4 = 3.40
Verdict: HELD
Largest discrepancy: Correct wall colour to documented clapboard appearance (pale/white with white trim); modelled brown walls misidentify the house.
footprintProblem: none
Confident L-plan footprint matches main house plus NW ell; steep gable roof, lower ell ridge and large centre chimney match photos/Section 7.
Five-bay front with centre door and two-bay depth are correct; window rhythm is regular.
Gable-front upper windows and ell end door are inference; no dormers invented, which is correct.
Brown wall palette contradicts the pale clapboard house with white-trim sash in evidence, dropping materials below bar.
Footprint fit is good; fix is materials/detail, not identity.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Remove the unevidenced front shutters — single boxes, some centred on sash rather than flanking pairs.
footprintProblem: none
Pale/white clapboard with white trim, stone foundation and eaves cornice correct the prior materials failure; L-plan, five-bay rhythm and centre chimney unchanged.
Shutter addition is complexity without photo evidence and partly occludes windows, a minor regression within an otherwise clear improvement.
Improvement vs prior 3.40; pass bar met in every category.
