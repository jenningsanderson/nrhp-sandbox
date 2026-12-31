---
nrhp_ref: 85001314
name: Giffin House
state: new-hampshire
county: sullivan
city: Goshen
address: NH 10
gers_id: 72f4043f-d22b-4f09-9851-9f9e0e4122c3
overture_version: 2
status: finished
held_reason: null
lon: -72.14710781666666
lat: 43.29907476666667
eave_height_m: 3.0
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001314
sculpt: sculpt.py
anchor:
  lon: -72.14710781666666
  lat: 43.29907476666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ca64822b6a0952c0eecca90947a64540c54ec296680952c0524a630f48a6454047a00b34690952c05d34643c4aa6454099daadc06b0952c0f9d04f8248a64540a5434c2e6b0952c0f9049a1947a6454088e821646a0952c0a08b868c47a64540ca64822b6a0952c0eecca90947a64540
  bbox:
  - -72.1472017
  - 43.2990429
  - -72.1470086
  - 43.2991405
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
  sculptor_agent: 9b3750e9-3eaf-4aa3-ab87-44aadf73783f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001314 — Giffin House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive match (identity_held), awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1835 Mill Village schoolhouse, 1-story plank/clapboard 18x27ft, granite foundation, asphalt gable, door eastern extreme of south elevation in enclosed 1-bay gable entry porch, irregular 2/2 sash plain surrounds, 3x1-bay ell west on concrete piers gable/clapboard; garage N separate. Photo: white walls, dark shingle steep roof, 5-window band south, entry porch right/east, ell left/west, brick chimney.

## Match decision

Chosen 72f4043f 94.8m2 dist21.3 score18.7 nearest <=25m assumptive identity_held: complex outline main+west ell+entry porch, main block modelled 8.5x5.9m vs nomination 27x18ft; area ~2x main (ell/porch/merge). Rejected farther Route-10 cluster candidates 90m+ (Burford/Pike houses). Chosen GERS `72f4043f-d22b-4f09-9851-9f9e0e4122c3` v2, score 18.7, dist 21.3 m, area 94.8 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-72.14710781666666, 43.29907476666667), never the NRHP point (-72.14745639499995, 43.299036181000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks (u at 24.8°) with gable roofs per nomination/photo.
2. Openings/features: bay rhythm, doors/windows per Section 7/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, foundation/eave bands, porch/steps/entry surround as documented; lettering not modelled.

Heights eave 3.0 m / total 6.1 m from storey form, nomination dimensions and photo pitch. Mapillary not used — NPS text/photos sufficient. Gaps/inference flagged in match decision.

## Judge reviews

# Judge review — 85001314 Giffin House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Verify ell/entry-porch junction against second photo; main block already matches 27x18 ft well.
footprintProblem: merged

One-storey white schoolhouse, steep dark gable, five-window south band, enclosed entry porch at east extreme and west ell match photo.
Brick chimney, granite foundation band and irregular sash rhythm present.
Entry porch gable is small but correctly placed; ell on piers not differentiated.
Complex outline includes ell/porch; main dimensions close to nomination, identity assumptive but convergent.
