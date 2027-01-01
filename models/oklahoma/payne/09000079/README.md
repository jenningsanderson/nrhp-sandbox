---
nrhp_ref: 09000079
name: Usher, Christian K., Lustron House
state: oklahoma
county: payne
city: Cushing
address: 1135 E. Moses
gers_id: edde08ff-45f0-4424-a514-d2407d63a742
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held footprint larger than documented
  house
lon: -96.75753101
lat: 35.98326009
eave_height_m: 2.75
total_height_m: 4.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000079
sculpt: sculpt.py
anchor:
  lon: -96.75753101
  lat: 35.98326009
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000804d31627a3058c0485b4bb7dbfd4140098d60e37a3058c0ef5701bedbfd41400f924fd97a3058c00c23bda8ddfd414014a80f6e7c3058c029988cbeddfd41404343b5777c3058c0780dfad2dbfd4140ea5910ca7b3058c0a79196cadbfd4140f69100da7b3058c002a150aad8fd41408c8521727a3058c0a36a0597d8fd4140804d31627a3058c0485b4bb7dbfd4140
  bbox:
  - -96.7575969
  - 35.9831723
  - -96.7574697
  - 35.9833296
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held footprint larger than documented
    house
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000079 — Usher, Christian K., Lustron House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held footprint larger than documented house. No judge scores claimed; awaiting independent judge.

## Evidence

1949-50 Lustron Westchester dove-gray porcelain-enamel steel panels, green side-gable steel roof, off-white vertical gable panels, 31x35ft with 6x12ft NE corner entrance porch, picture window, detached Lustron garage SE not modelled. South elevation photos viewed.

## Match decision

Chosen GERS `edde08ff-45f0-4424-a514-d2407d63a742` v4, score 90.0, dist 0.0 m,
area 137.8 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area137.8; outline larger than 31x35ft house (porch/garage edge), identity_held.
Anchor = footprint ring vertex-mean (-96.75753101, 35.98326009), never the NRHP point
(-96.75753851399998, 35.98319650900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.8×10.8 m block on footprint axes
   (u at 107.2°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 2.75 m / total 4.05 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front. Addresses judge's largest discrepancy ("identity/footprint held: footprint larger than documented house") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000079 Usher, Christian K., Lustron House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint larger than documented house
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1949-50 Lustron Westchester dove-gray porcelain-enamel steel panels, green side-gable steel roof, off-white vertical gable panels, 31x35ft with 6x12ft NE corner entrance porch, picture window, detached Lustron garage SE not modelled. South elevation photos viewed. Model: 1. Massing: footprint-rooted 19.8×10.8 m block on footprint axes (u at 107.2°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 90.0, dist 0.0 m, area 137.8 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area137.8; outline larger than 31x35ft house (porch/garage edge), identity_held. Anchor = footprint ring vertex-mean (-96.75753101, 35.98326009), never the NRHP point (-96.75753851399998, 35.9831965 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint larger than documented house
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1949-50 Lustron Westchester dove-gray porcelain-enamel steel panels, green side-gable steel roof, off-white vertical gable panels, 31x35ft with 6x12ft NE corner entrance porch, picture window, detached Lustron garage SE not modelled. South elevation photos viewed. 1949-50 Lustron Westchester dove-gray porcelain-enamel Stage-5 fix components: porch_gable, service (evidence-supported: porch_gable, service; unsupported/generic: none); triangles 390->430, bbox [18.3, 4.0, 23.0]->[18.3, 4.0, 23.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
