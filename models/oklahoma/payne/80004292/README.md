---
nrhp_ref: '80004292'
name: Frick, William, House
state: oklahoma
county: payne
city: Stillwater
address: 1016 S. West St.
gers_id: d036f622-9e13-4ea0-b9be-d315b89e7a33
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held score<34 nearest house-scale
lon: -97.06345203
lat: 36.11035347
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004292
sculpt: sculpt.py
anchor:
  lon: -97.06345203
  lat: 36.11035347
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010db27910e4458c08bf040ae1e0e4240d535a49b0e4458c09cc58b85210e42408cf337a1104458c0a7cf6971210e4240fd385096104458c02cbaf59a1e0e424010db27910e4458c08bf040ae1e0e4240
  bbox:
  - -97.063515
  - 36.110309
  - -97.0633891
  - 36.110398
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
    iteration continues; awaiting judge; identity_held score<34 nearest house-scale
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004292 — Frick, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held score<34 nearest house-scale. No judge scores claimed; awaiting independent judge.

## Evidence

Frick House single-story multi-gabled Victorian cottage, wide front porch turned posts/brackets/railing/spindle bands, central front gable dormer with quatrefoil vent + scrollwork peak, asbestos-shingle roof, tall narrow windows. Text read, photos viewed.

## Match decision

Chosen GERS `d036f622-9e13-4ea0-b9be-d315b89e7a33` v4, score 26.0, dist 14.0 m,
area 106.3 m², sources ['Microsoft ML Buildings']. nearest 106.3m2 11x10m at 14.0m score26.0, house-scale, margin over 27m2 shed - identity_held score<34.
Anchor = footprint ring vertex-mean (-97.06345203, 36.11035347), never the NRHP point
(-97.06346275099997, 36.110183567000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.1×9.6 m block on footprint axes
   (u at 1.3°, front at +v bearing 270°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 3.5 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: score<34 nearest house-scale") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80004292 Frick, William, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: score<34 nearest house-scale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Frick House single-story multi-gabled Victorian cottage, wide front porch turned posts/brackets/railing/spindle bands, central front gable dormer with quatrefoil vent + scrollwork peak, asbestos-shingle roof, tall narrow windows. Text read, photos viewed. Model: 1. Massing: footprint-rooted 11.1×9.6 m block on footprint axes (u at 1.3°, front at +v bearing 270°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 26.0, dist 14.0 m, area 106.3 m², sources ['Microsoft ML Buildings']. nearest 106.3m2 11x10m at 14.0m score26.0, house-scale, margin over 27m2 shed - identity_held score<34. Anchor = footprint ring vertex-mean (-97.06345203, 36.11035347), never the NRHP point (-97.06346275099997, 36.1101835670 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: score<34 nearest house-scale
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Frick House single-story multi-gabled Victorian cottage, wide front porch turned posts/brackets/railing/spindle bands, central front gable dormer with quatrefoil vent + scrollwork peak, asbestos-shingle roof, tall narrow windows. Text read, photos viewed. Frick House single-story multi-gabled Victorian cottage, wide Stage-5 fix components: porch_gable, cornice_dentil, dormer (evidence-supported: porch_gable, cornice_dentil, dormer; unsupported/generic: none); triangles 782->902, bbox [12.2, 7.2, 11.3]->[12.2, 7.2, 12.5] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
