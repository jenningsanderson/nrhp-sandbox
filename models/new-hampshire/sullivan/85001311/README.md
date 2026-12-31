---
nrhp_ref: 85001311
name: Covit House
state: new-hampshire
county: sullivan
city: Goshen
address: Goshen Center Rd.
gers_id: ae1b65f5-a12f-4b75-ad6b-76c470c04017
overture_version: 4
status: finished
held_reason: null
lon: -72.114644475
lat: 43.295224
eave_height_m: 3.3
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001311
sculpt: sculpt.py
anchor:
  lon: -72.114644475
  lat: 43.295224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d559d2f6540752c0f17ad56fcba5454015b3b9c5570752c01bcc704dcba5454074bbf2b4570752c09983fb5cc8a545406902a0e5540752c07032607fc8a54540d559d2f6540752c0f17ad56fcba54540
  bbox:
  - -72.1147322
  - 43.2951771
  - -72.1145567
  - 43.2952709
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

# 85001311 — Covit House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: assumptive match (identity_held), awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1800 1.5-story plank/clapboard cape; main 28x24ft 5x2 bays gable, central chimney just front of ridge, 4-pane transom entry, 9/6 sash plain surrounds, granite foundation; ell 26x15ft 5x2 recessed 9ft, chimney back of ridge; utility SW/barn SE separate. Photo: dark clapboard, white trim/eave band, main left taller, ell right lower recessed, 2 brick chimneys.

## Match decision

Chosen ae1b65f5 137.0m2 13.9x9.9m dist19.1 score50.9 polygon-overlap1.00; REJECTED b9fa25ba 251m2 score47.1 dist22.9 as barn/complex (2.5x nomination main+ell ~98m2, SE barn). Margin small and footprint enlarged/merged, so assumptive identity_held despite score>=34. Ell width compressed to footprint. Chosen GERS `ae1b65f5-a12f-4b75-ad6b-76c470c04017` v4, score 50.9, dist 19.1 m, area 137.0 m², sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-72.114644475, 43.295224), never the NRHP point (-72.11454886433137, 43.29544378423103).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks (u at 1.9°) with gable roofs per nomination/photo.
2. Openings/features: bay rhythm, doors/windows per Section 7/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, foundation/eave bands, porch/steps/entry surround as documented; lettering not modelled.

Heights eave 3.3 m / total 6.5 m from storey form, nomination dimensions and photo pitch. Mapillary not used — NPS text/photos sufficient. Gaps/inference flagged in match decision.

5. Fix round (stage-5, after HELD judge verdict): both chimneys now brick-red and smaller (accent swap to brick, sash now trim; main stack 0.95->0.65 m wide / 7.45->6.9 m, ell 0.85->0.6 m / 6.5->6.1 m, positions just front/back of ridge per nomination); corrected bay rhythm to documented 5-bay main front (central door+transom) and 5-bay ell front, 2-bay backs; granite foundation darkened, white eave band retained.

## Judge reviews

# Judge review — 85001311 Covit House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Make both chimneys brick-red and smaller; white accent stacks dominate the roofline vs photo.
footprintProblem: merged

Main cape plus recessed lower ell, two entry doors, regular sash and dark clapboard/white eave band match photo composition.
Ell width is compressed to the footprint and bay rhythm is approximate (documented 5x2 each).
Chimney material/colour wrong (white accent, should be brick) and stacks oversize.
Footprint enlarged vs nomination main+ell; margin over barn candidate small, identity assumptive.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ell width compressed to enlarged merged footprint and identity assumptive despite polygon overlap.
footprintProblem: merged
Both chimneys brick-red/smaller at documented ridge positions, corrected 5-bay main and 5-bay ell fronts with 2-bay backs, darkened granite foundation, white eave band retained.
Bay rhythm now documented and regular, no silhouette regression. Improvement 3.00→3.60.
