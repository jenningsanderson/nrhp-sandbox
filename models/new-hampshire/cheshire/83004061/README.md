---
nrhp_ref: 83004061
name: Perry, Ivory, Homestead
state: new-hampshire
county: cheshire
city: Dublin
address: Corner Valley and Dooe Rds.
gers_id: 30463735-2981-4ff5-b6c0-ba6e4ea5dd40
overture_version: 4
status: held
lon: -72.0003461
lat: 42.877483
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004061
sculpt: sculpt.py
anchor:
  lon: -72.0003461
  lat: 42.877483
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fc2603f6070052c0abc6b71c54704540b4498ff0070052c0129898785170454015e86e32050052c0cad12d8551704540394b242c050052c0f65c4b6d4e704540b71380da030052c09c5901744e704540da8d3ee6030052c0763d2c2f54704540fc2603f6070052c0abc6b71c54704540
  bbox:
  - -72.0004859
  - 42.8773934
  - -72.0002352
  - 42.8775691
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-7): Chosen 30463735 v4 score5.2 dist34.8m
  area245.3m2; second candidate 7f450e9d 39.9m/91.8m2 rejected as too small for main+ell
  (likely outbuilding). 25-50m band, convergence: large L/stepped footprint fits extended-plan
  main-plus-rear-ell at Valley/Dooe corner.... footprint fit 2 (JUDGE, mean 3.20 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-7): Chosen 30463735 v4 score5.2
    dist34.8m area245.3m2; second candidate 7f450e9d 39.9m/91.8m2 rejected as too
    small for main+ell (likely outbuilding). 25-50m band, convergence: large L/stepped
    footprint fits extended-plan main-plus-rear-ell at Valley/Dooe corner.... footprint
    fit 2 (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004061 — Perry, Ivory, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `rounds/stage-5.gltf` (= candidate, stage-5 fix).
Status held, assumptive identity (identity_held) as below; awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

Frame extended-plan clapboarded house: late-Georgian main block, standard 5-bay facade, 12/12 windows, central transomed doorway with pilasters and heavy cornice, 2 inside chimneys, slate roof; originally c.1767 1.5-story Cape, 2nd floor added c.1820; 1.5-story ell to rear converted from sheds. Facing west on corner lot. Photo 1 viewed: weathered clapboard 2-story main block, 5-bay front, lower ell extending right/rear.

## Match decision

Chosen 30463735 v4 score5.2 dist34.8m area245.3m2; second candidate 7f450e9d 39.9m/91.8m2 rejected as too small for main+ell (likely outbuilding). 25-50m band, convergence: large L/stepped footprint fits extended-plan main-plus-rear-ell at Valley/Dooe corner. Assumptive identity_held.
Anchor = footprint ring vertex-mean (-72.0003461, 42.8774830), never the NRHP point [-71.99985492499997, 42.877244165000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/ell/wing volumes and roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors, windows, dormers per text/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, bands/cornices, porch columns/deck, shutters/steps as documented.

Eave 5.8m/total 8.6m main (ell 3.4/6.0m) from 2-story form + photo; Overture height 6.15m not used as ridge. Palette in sculpt.py WALL/ROOF/ACCENT/TEXTURE from text/photo.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge: oversized ell + invented SE shed range, merged footprint): SE shed range removed, ell shrunk/lowered to subordinate 1.5-story rear ell (4.6x7.2m, 3.0/5.2m) inside footprint, walls pale renovated clapboard, chimneys brick accent. Identity at 34.8m still assumptive/unverified.

## Judge reviews

# Judge review — 83004061 Perry, Ivory, Homestead
Judge agent: f7013783-a33a-4a7a-a595-ef115fcd7635 (separate judge)
Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Oversized ell plus invented south-east shed range likely merges an outbuilding; verify identity at 34.8m and reduce to main block + 1.5-story rear ell.
footprintProblem: merged
Text/photo: late-Georgian 5-bay main block, 12/12 sash, transomed pilastered doorway, 2 inside chimneys, slate roof, 1.5-story rear ell. Main block bay rhythm, doorway surround and cornice are good. Ell is oversized and extra shed range extends the complex beyond the description, suggesting merged footprint/outbuilding. Weathered taupe walls and white chimneys miss renovated clapboard/brick. Score 5.2 at 34.8m is weak identity evidence.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/footprint fit unresolved at 34.8m (score 5.2): model now underfills the 245.3m2 outline, so verify this is not a merged footprint.
footprintProblem: unsure-match
Improvement vs prior 3.00: invented SE shed range removed, ell shrunk/lowered to subordinate 1.5-story rear ell, brick chimneys replace white.
No regression: 5-bay front, doorway pilasters/cornice and regular sash rhythm retained; simplification is evidence-based.
