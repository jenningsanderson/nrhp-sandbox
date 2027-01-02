---
nrhp_ref: '72000922'
name: Brinegar Cabin
state: north-carolina
county: alleghany
city: Whitehead
address: At mi. 238.5, Blue Ridge Pkwy.
gers_id: 2cc61498-fcda-4a7a-ab9e-98853fa20c0f
overture_version: 1
status: finished
held_reason: null
lon: -81.14573359
lat: 36.4186752
eave_height_m: 2.8
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000922
sculpt: sculpt.py
anchor:
  lon: -81.14573359
  lat: 36.4186752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b8a51f1e534954c07090b52b993542404cd5873f544954c082cd943199354240c9529044544954c0061445a396354240b7d09508544954c0dd9497a1963542404c906c09544954c078cf262c963542407024d060534954c024d1cb2896354240db64f95f534954c0f4d6659d963542406ac3bc22534954c060178f9c96354240b8a51f1e534954c07090b52b99354240
  bbox:
  - -81.1457683
  - 36.418645
  - -81.1456981
  - 36.4187376
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000922 — Brinegar Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story log house covered with lapped siding on uncoursed fieldstone foundation, gable roof with early wooden shingles; only front (east) opening is central board-and-batten entrance with plain heavy surround; tiny window beside large stone chimney on south end, slightly larger 6/2 sash on north wall, rectangular louvred vent near north gable apex; rear (west) shed addition with smaller stone chimney south side, central rear door flanked by 4/2 sash windows; frame outbuilding NW not modelled. NPS Text+Photos PDFs digitized: Section 7 read, photo 1 viewed (steep wood-shingle roof, massive south stone chimney, horizontal siding, central front door).
Evidence quality: NPS nomination text + photos (digitized). Mapillary not used.

## Match decision

Chosen GERS `2cc61498-fcda-4a7a-ab9e-98853fa20c0f` v1, score 37.8, dist 27.2 m,
area 59.2 m², sources OpenStreetMap.
score 37.8, name-sim 1.00 'Brinegar Cabin', area 59.2 m2; Spring house (8.5 m2) rejected as outbuilding. NRHP point 27.2 m from footprint (locator offset); name+form converge.
Anchor = footprint ring vertex-mean (-81.14573359, 36.41867520), never the NRHP point
(-81.14548382099997, 36.41848509400006).
Identity held: no.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 89.3°, 8.6×6.2 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.

Heights eave 2.8 m / total 4.9 m inferred from documented storey
count and form (Overture height: None). Palette WALL [0.42, 0.33, 0.24, 1],
ROOF [0.48, 0.42, 0.34, 1], ACCENT [0.38, 0.34, 0.3, 1], texture wood.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — alleghany/72000922 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 4/4.5/3/3.5/4 = 3.8
Verdict: PASS
Largest discrepancy: South stone chimney (1.55 m square, to 5.9 m vs 4.9 m total height) dominates the silhouette beyond even its documented massiveness; wall color reads dark log rather than lapped siding.
footprintProblem: none

## Critique
Massing/roof: one-story main block, steep wood-shingle gable and rear shed addition within the footprint match NPS text/photo. Openings: exemplary restraint — sole central front board-and-batten door, tiny south window, 6/2 north sash, north gable vent, rear door flanked by 4/2 sash, all as documented. Features: massive south + smaller shed stone chimneys and fieldstone foundation present; front steps minor inference. Materials: wood/shingle/stone palette plausible; siding-over-log not distinguished. Footprint: name-sim 1.00 'Brinegar Cabin', 59.2 m2, locator offset explained; chimneys project outside polygon as expected for exterior stacks.

## Regression / detail check
Regression/detail: no invented windows/porch — detail pass clean; vent and tiny window correctly placed. Only chimney scale/color keep features/materials from higher scores.
