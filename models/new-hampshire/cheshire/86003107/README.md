---
nrhp_ref: 86003107
name: Townsend, Jabez, House
state: new-hampshire
county: cheshire
city: Harrisville
address: E. Harrisville and Cherry Hill Rds.
gers_id: 01eaabbe-b94c-4d28-b094-1424a346c728
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-10): Chosen GERS `01eaabbe-b94c-4d28-b094-1424a346c728`
  v4, score 19.7, dist 20.3 m, area 50.9 m², sources Microsoft ML Buildings. Assumptive,
  identity_held flagged. Anchor = footprint ring vertex-mean (-72.03702205, 42.930002875),
  never the NRHP point... footprint fit 2 (JUDGE, mean 3.2 HELD)'
lon: -72.03702205
lat: 42.930002875
eave_height_m: 3.3
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003107
sculpt: sculpt.py
anchor:
  lon: -72.03702205
  lat: 42.930002875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000094d27d4a5f0252c02b604c440977454041f163cc5d0252c01f566e5809774540fa2af9d85d0252c0a78f65660b7745404c0c13575f0252c048591a530b77454094d27d4a5f0252c02b604c4409774540
  bbox:
  - -72.0370691
  - 42.9299703
  - -72.036975
  - 42.9300354
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-10): Chosen GERS `01eaabbe-b94c-4d28-b094-1424a346c728`
    v4, score 19.7, dist 20.3 m, area 50.9 m², sources Microsoft ML Buildings. Assumptive,
    identity_held flagged. Anchor = footprint ring vertex-mean (-72.03702205, 42.930002875),
    never the NRHP point... footprint fit 2 (JUDGE, mean 3.2 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003107 — Townsend, Jabez, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 / survey text read; Photos PDF p.1 viewed)

Evidence read/seen: NPS Text (Harrisville survey IP-4) + Photos p.1 viewed. 1853 1.5-story sidehall Greek Revival, gable-end-to-street, faces east at SE corner East Harrisville/Cherry Hill Rds, red clapboard white trim, shouldered architraves over 6/6 windows and principal entry, large upstairs dormer, rear ell and freestanding garage added. Photo: dark red main gable section with upper window, large lower window, recessed entry, side dormer, ell/garage beyond.
MATCH assumptive identity_held: nearest candidate 01eaabbe dist20.3m score19.7, 50.9m2 7.4x6.9m = main gable block only; rear ell/garage in photo lie outside this footprint and are not modelled; ML height 3.0m is low for 1.5 stories, flagged. Next candidates 62.7m+ rejected as farther/smaller. Anchor=footprint ring vertex-mean.

## Match decision

Chosen GERS `01eaabbe-b94c-4d28-b094-1424a346c728` v4, score 19.7, dist 20.3 m,
area 50.9 m², sources Microsoft ML Buildings.
Assumptive, identity_held flagged.
Anchor = footprint ring vertex-mean (-72.03702205, 42.930002875), never the NRHP point
(-72.03710740299994, 42.93021461600006). Mapillary not used — NPS text/photos sufficient.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 2.0°), roof form per nomination/photo.
2. Openings/features: doors, windows, dormers per text/photo.
3. Refinement: bands/cornerboards, chimneys, steps/porch trim as documented; lettering not modelled.
5. Fix round (stage-5): documented rear (west) ell and freestanding garage modelled beyond the 50.9 m² fragment footprint (placement inferred from photo, flagged), side dormer enlarged, chimney brick-red (wall mat, was white), granite foundation band. Judge 3/3/3/4/2=3.0 HELD, footprintProblem fragment — fuller footprint still not obtained.

Heights eave 3.3 m / total 6.1 m. Eave 3.3m/total 6.1m from 1.5-story Greek Revival form and photo proportion; ML height not used.
Wall [0.45, 0.16, 0.13, 1], roof [0.27, 0.25, 0.24, 1], accent [0.92, 0.91, 0.88, 1], clapboard texture.

## Judge reviews

# Judge review — 86003107 Townsend, Jabez, House
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Model rear ell/garage or obtain fuller footprint; current 50.9 m2 fragment covers main gable block only.
footprintProblem: fragment
Red clapboard, white trim, gable-end-to-street 1.5-story sidehall form and principal entry/window match survey/photo.
Large side dormer is present but small/triangular in render; shouldered architraves are only suggested by trim boxes.
Rear ell and freestanding garage visible/documented are omitted, so composition is incomplete.
Assumptive nearest footprint is fragmentary and identity remains held; white chimney is also wrong material.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Obtain a fuller footprint and verify the inferred rear-ell/garage placement, which lies entirely beyond the 50.9 m2 fragment.
footprintProblem: fragment
Ell and freestanding garage now complete the documented composition, chimney is brick-red and foundation granite; openings remain regular with no stage-3 regression.
Side dormer still renders as a small triangular projection despite enlargement, and architraves are only suggested; improvement 3.0 to 3.2, held on footprint fit 2.
