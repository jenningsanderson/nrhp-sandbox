---
nrhp_ref: '100000828'
name: Meem, John Gaw and Faith Bemis, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 3707 Old Santa Fe Trail
gers_id: 4210fa8f-8b2d-4268-84a0-e1ebde8b6cfa
overture_version: 2
status: finished
held_reason: null
lon: -105.91925079565218
lat: 35.666958952173914
eave_height_m: 6.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000828
sculpt: sculpt.py
anchor:
  lon: -105.91925079565218
  lat: 35.666958952173914
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000006bb2eb83d17a5ac0c490419369d54140772c5b90d27a5ac0dbb86a436ad541403a22dfa5d47a5ac015a8c5e061d5414092a68b5ed77a5ac0f183f3a963d54140504134a9d77a5ac0a41af67b62d541401a87fa5dd87a5ac09e9f3df262d54140d8327447da7a5ac0aef545425bd54140c0ae264fd97a5ac04f07b29e5ad54140fd2bd093d77a5ac0ecccf39661d54140bde9f1d6d47a5ac052b241cb5fd54140a5486359d57a5ac0f4f7f7be5dd541406f078fdbd47a5ac0faa0c26c5dd54140c8917307d67a5ac0f04c689258d541407b849a21d57a5ac009a9dbd957d541405ecaafd5d47a5ac00242902859d54140536ae514d37a5ac08654f60258d54140e2276959d27a5ac0311c19f55ad5414005b6943dd37a5ac04211418b5bd54140709a99f4d27a5ac0bffedab05cd541409ad18f86d37a5ac09b0e53115dd541403be3fbe2d27a5ac0ff85d4a35fd5414076cafed4d37a5ac0e1f65f4260d54140e1dfb1e9d27a5ac0af1e9cf463d541406bb2eb83d17a5ac0c490419369d54140
  bbox:
  - -105.9195727
  - 35.6667435
  - -105.9190378
  - 35.6673054
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000828 — Meem, John Gaw and Faith Bemis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Territorial Revival, 8,900sqft U-shaped house with short NE panhandle around terraced lawn, two-story core wing at southeast, separate bedroom/apartment wings attached by portales, uphill service/garage wing, adobe/stone/clay walls, flat asphalt/gravel roofs, blue doors in photos, stone masses. Text-embedded photos viewed (portal, garage wing, lawn facade, blue-door wing); Photos PDF not digitized.

Nomination availability: Text digitized and read (Section 7, photos embedded and viewed); Photos PDF not digitized (placeholder). Mapillary not used.

## Match decision

Chosen GERS `4210fa8f-8b2d-4268-84a0-e1ebde8b6cfa` v2, score 51.4, dist 45.1 m,
area 844 m², sources OpenStreetMap.
REASSIGNED by name/size: top candidate 815e56e5 (92m2 fragment, 4.0m, score 66.0, polygon-overlap) rejected as one wing fragment; chosen third 4210fa8f named 'John Gaw and Faith Bemis Meem House' (name-sim 0.86), 844m2, 45.1m, polygon-overlap 1.00, U-plan matching 8,900sqft. Anchor unverified.
Anchor = footprint ring vertex-mean (-105.91925079565218, 35.666958952173914), never the NRHP point
(-105.91867112133369, 35.66700906878916).

## Model / stages / palette / heights

1. Massing: U-plan wings around lawn court, two-story SE core. Envelope 59.8×39.8 m at 74° in footprint frame, centre offset (8.7,3.4) from anchor.
2. Openings/features: Casements and blue doors both floors of core.
3. Refinement: Portal posts/roof, chimneys.

Heights eave 6.4 m / total 7.0 m: Two-story core / one-story wings from Section 7; no Overture height.
Gaps/inference: Interlocking masses simplified to four wings; stables/corral/outbuildings omitted; garage doors not modelled.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Removed detached portal strip; portale links rebuilt attached on courtyard faces (head link + west/east inner strips, posts at scale), regular courtyard/core casements filling blank elevations, terraced court slab, core parapet band; pale flat roofs.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 100000828 Meem, John Gaw and Faith Bemis, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`100000828-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 4/3/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Portale links between wings are token posts; openings sparse on the U-plan wings
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
U-plan around the terraced lawn, two-story southeast core and named 844 m2 footprint matching 8,900 sq ft are convincing; blue-door accent is right. Stone masses, battered walls and portal structure are weak, and several elevations are near-blank beige.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact/Text photos. U-plan around terraced court, two-story SE core, attached portale links and regular courtyard casements now read; blue accent retained, pale roofs. Stone/battered-wall texture still generic.
Re-judge scores: 4/3/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Stone masses and battered walls remain generic stucco slabs
footprintProblem: none
