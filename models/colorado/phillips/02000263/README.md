---
nrhp_ref: 524467
name: Shirley Hotel
state: colorado
county: phillips
city: Haxtun
address: 101 S. Colorado Ave.
gers_id: a6f50944-ed25-428e-a155-950ad1437764
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.62898009444444
lat: 40.64184558888889
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000263
sculpt: sculpt.py
anchor:
  lon: -102.62898009444444
  lat: 40.64184558888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000a4a99ecc3fa859c00af0822d1b5244402e0fe37f3ca859c0f8b2a3271b5244404035b9733ca859c0e4897b87365244405b33e83a43a859c008043a9336524440ba522a3c43a859c0df484508345244400986185440a859c062cb3c033452444068a55a5540a859c0282f8dba3152444027e4de5740a859c0c00644882b524440f6cc374742a859c013059f8b2b52444055ec794842a859c0a9e4524b29524440b3ff4b6345a859c0bb21325129524440a7de646545a859c08eaf3db3245244400db045c142a859c0113235ae24524440a26f1cc242a859c0e39f6351225244409269238d40a859c0fae1314d22524440f188658e40a859c00d11dced1f524440b0ca85ca3fa859c0795105ed1f524440a4a99ecc3fa859c00af0822d1b524440
  bbox:
  - -102.6292356
  - 40.6414537
  - -102.6286897
  - 40.6422905
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000263 — Shirley Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; shared/merged block footprint 2528m2 with 86001454; modelled hotel portion offset north. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

2-story L-plan approx 51x110ft dark red brick hotel flat roof, east storefront recessed entry + hotel entrance canopy, tripartite windows terra-cotta sills/flat arches, decorative parapet panels, 1-story infill addition. Photo1 viewed. Shared merged block footprint with Haxtun bank.

## Match decision

Chosen GERS `a6f50944-ed25-428e-a155-950ad1437764` v1, candidate #0, score 39.0, dist 1.0 m,
area 2527.5 m², name None, sources ['OpenStreetMap'], evidence ['dist 1.0m'].
Footprint problem: shared/merged block footprint 2528m2 with 86001454; modelled hotel portion offset north.
Anchor = footprint ring vertex-mean (-102.62898009444444, 40.64184558888889), never the NRHP point [-102.62867818899997, 40.64225903000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.5×15.5 m block on footprint axes (u at 93.3°,
   front at +v), flat roof, eave 7.8 m / total 8.6 m.
2. Openings/features: 7 front bays, 2 floor(s), rect windows, central door;
   features: canopy.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.4, 0.38, 0.36, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 02000263 Shirley Hotel

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3.5, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 2 (mean 2.90)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: L-plan, storefront/recessed entries, tripartite windows and decorative parapet panels weak; shared merged 2528m2 block footprint with Haxtun bank
footprintProblem: too-big
