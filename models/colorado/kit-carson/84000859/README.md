---
nrhp_ref: 84000859
name: Burlington State Armory
state: colorado
county: kit-carson
city: Burlington
address: 191 14th St.
gers_id: 5a4a3604-91bd-42b7-aaea-c6c2dd2a9029
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.26841808
lat: 39.3020835
eave_height_m: 9.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000859.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000859.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000859
sculpt: sculpt.py
anchor:
  lon: -102.26841808
  lat: 39.3020835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007fd29a302b9159c0c85cbe9aa8a64340f633ab2d2b9159c066cc13beada64340f87cde9e319159c0364877c6ada64340b7bb62a1319159c003194ba2a8a643407fd29a302b9159c0c85cbe9aa8a64340
  bbox:
  - -102.2686542
  - 39.3020204
  - -102.2682604
  - 39.3021782
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000859 — Burlington State Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1926 2.5-story brick armory, battlement roofline, central pavilion twin polygonal towers flanking segmental-arch granite entrance STATE ARMORY, corbelled cornice stringcourse, double stairway, thin tower window breaks. Photo1 viewed.

## Match decision

Chosen GERS `5a4a3604-91bd-42b7-aaea-c6c2dd2a9029` v5, candidate #0, score 115.0, dist 0.0 m,
area 590.9 m², name Burlington State Armory, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Burlington State Armory'"].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-102.26841808, 39.3020835), never the NRHP point [-102.26861877199997, 39.30217011800005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.9×17.3 m block on footprint axes (u at 179.8°,
   front at +v), flat roof, eave 9.2 m / total 10.4 m.
2. Openings/features: 5 front bays, 2 floor(s), rect windows, central door;
   features: towers2,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.5, 0.26, 0.2, 1] roof [0.35, 0.32, 0.3, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 84000859 Burlington State Armory

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 2, materials/color 3.5, footprint fit 4.5 (mean 3.30)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: twin polygonal towers, battlement roofline and segmental-arch granite entrance with double stairway barely token-sized on plain flat block
footprintProblem: none
