---
nrhp_ref: '10000108'
name: Arizona Army National Guard Arsenal
state: arizona
county: maricopa
city: Phoenix
address: 5636 E. McDowell Rd., M5320
gers_id: b97013c1-f236-42ae-9096-43479b23b396
overture_version: 3
status: held
held_reason: 'identity_held: reassigned by name/dimension convergence'
lon: -111.96911251
lat: 33.46678419
eave_height_m: 5.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000108
sculpt: sculpt.py
anchor:
  lon: -111.96911251
  lat: 33.46678419
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000020000000e0000004c8e3ba503fe5bc0ff17192ebcbb4040812ed0a403fe5bc011df2ea0bcbb4040e3e9f06bfffd5bc02e26ec91bcbb4040e3d2e759fffd5bc050b12083cbbb4040b730c15f02fe5bc04aac318dcbbb4040a081a2c30dfe5bc09ed89eb4cbbb40406af816d60dfe5bc0e78d93c2bcbb40400d8f58e608fe5bc04696ccb1bcbb4040d8eec3e608fe5bc0c98e8d40bcbb4040c62a4aae07fe5bc0e1d05b3cbcbb4040918ab5ae07fe5bc058bf3edfbbbb4040bccd1b2705fe5bc08843dbd6bbbb4040f16db02605fe5bc01155f833bcbb40404c8e3ba503fe5bc0ff17192ebcbb4040090000009dc2a5be07fe5bc01b9b1da9bebb4040e3ad4e290afe5bc05757aab0bebb40401332eb200afe5bc036de67a6c5bb4040177e158502fe5bc0c56a3d8dc5bb4040e7f9788d02fe5bc016681c8fbebb4040217c838a05fe5bc010632d99bebb4040217c838a05fe5bc0bcc0f6ddbebb4040d2623abe07fe5bc0f87c83e5bebb40409dc2a5be07fe5bc01b9b1da9bebb4040
  bbox:
  - -111.9695945
  - 33.4666699
  - -111.9687104
  - 33.4671541
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: reassigned by name/dimension convergence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000108 — Arizona Army National Guard Arsenal

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed where digitized)

1936-37 WPA adobe arsenal/armory, single-story hollow rectangle 166x268ft around central courtyard 78x161ft, monumental arched gateway/sally port south, granite fieldstone foundation, 18in adobe walls with spatter-dash plaster warm gray, concrete parapet caps with crenellations at gateway, flat/gabled roofs behind parapets, concrete-framed openings, clay tile canales. Text read; photos in text.

## Match decision

Chosen GERS `b97013c1-f236-42ae-9096-43479b23b396` v3, score 12.9, dist 161.4 m,
area 3176.2 m², sources OpenStreetMap, Microsoft ML Buildings, margin vs best other candidate -13.5.
REJECT nearest 761m2 wing fragment; chosen candidate3 area3176.2m2 bbox82x54m name 'Arizona Military Museum' exactly matches documented 268x166ft (81.7x50.6m) hollow rectangle. identity_held reassignment, NRHP point offset ~161m north (bogus).
Anchor = footprint ring vertex-mean (-111.96911251, 33.46678419), never the NRHP point
(-111.96977479799995, 33.468606015000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.

Palette wall [0.78, 0.74, 0.68] / roof [0.55, 0.52, 0.48] / dark glass [0.08, 0.11, 0.15],
texture stucco. Heights eave 5.2 m / total 6.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 10000108 Arizona Army National Guard Arsenal (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF placeholder, photos in text. Identity held in README as reassigned, but name/dimension convergence is exact.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 4.0/3.5/4.0/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Reassigned identity (NRHP point about 161 m north of the chosen footprint) is the main uncertainty, mitigated by exact name and 268x166 ft dimension convergence; roofs behind parapets are simplified to flat pale caps
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Hollow-rectangle adobe arsenal around a central courtyard, monumental arched south gateway with crenellated parapet boxes, foundation band, canale trim boxes, regular concrete-framed openings on outer and courtyard elevations, and extent matching the documented dimensions all fit Section 7. Warm-gray spatter-dash palette with stucco TEXTURE (renderer-ignored) is correct; flat roof caps are pale trim behind parapets.

## Regression + detail check

Regression/detail: gateway, crenellations, canales and courtyard are evidenced defining features; openings regular/on-plane with courtyard-facing rows correctly offset. No unevidenced features. Footprint fit is capped at 3.5 for reassignment, not geometry. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.
