---
nrhp_ref: 03001196
name: Peach Springs Trading Post
state: arizona
county: mohave
city: Peach Springs
address: 863 W AZ 66
gers_id: 4fd51213-2f66-44b2-9aab-358554f37317
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.42746933
lat: 35.52905562
eave_height_m: 6.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001196
sculpt: sculpt.py
anchor:
  lon: -113.42746933
  lat: 35.52905562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000123fb5b05d5b5cc0e90fcd3cb9c34140dce6d7205d5b5cc0af93fab2b4c341407fedaa51595b5cc09df4bef1b5c34140613024cc595b5cc01247c3ceb9c34140addba0f65b5b5cc07ea19119b9c3414001f1040c5c5b5cc0d78a36c7b9c34140123fb5b05d5b5cc0e90fcd3cb9c34140
  bbox:
  - -113.4275934
  - 35.528952
  - -113.4273266
  - 35.5291079
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001196 — Peach Springs Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1928 Pueblo Revival trading post: uncoursed cobble stone in concrete, larger corner cobbles, concrete sills/lintels, two stories in front/one at rear, shed roof sloping front-to-rear behind low straight front parapet, stepped side parapets, symmetrical east/west wings flanking central bay, recessed front porch on four unhewn ponderosa vigas, rock pillars on massive bases, central 4ft 9-light door, second west door, casement/double-hung wood windows. Photos 1-3 viewed (construction + front).

## Match decision

Chosen GERS `4fd51213-2f66-44b2-9aab-358554f37317` v1, score 29.5, dist 10.5 m,
area 307.2 m², sources OpenStreetMap.
Chosen 307.2m2 candidate score29.5 dist10.5m over nearer 108.7m2 (6.3m): winged two-story-front massing/area convergence; smaller footprint cannot hold central bay+wings. Stone gas station to east is Osterman (09000543) ~150m away, not this footprint.
Anchor = footprint ring vertex-mean (-113.42746933, 35.52905562), never the NRHP point
(-113.42765907199998, 35.52890441900007). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.5×15.6 m block on footprint axes (u at 11.3°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): wings modelled proud of a genuinely recessed central porch, enlarged ponderosa vigas, rock pillars on massive bases, cobble coursing bands, wing windows on the new wing fronts. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 6.4 m / total 7.4 m from form stories + photo proportion.
Palette wall [0.55, 0.48, 0.42, 1] / roof [0.45, 0.38, 0.33, 1] / accent [0.25, 0.2, 0.16, 1], texture stone, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 03001196 Peach Springs Trading Post (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: symmetrical wings and recessed central porch are flattened into one rectangular block
footprintProblem: none

## Critique
Shed roof behind parapets and stone-toned palette are right in outline, and openings are regular, but the render reads as a plain warehouse: wing/central-bay hierarchy, four ponderosa vigas, rock pillars on massive bases and cobble texture are not legible. Identity remains assumptive (score 29.5, chosen over nearer smaller footprint on area convergence) and must stay flagged.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: wing/central-porch hierarchy and cobble stone still read as a striped rectangular warehouse in render; identity remains assumptive (score 29.5)
footprintProblem: none

### Critique
Wings proud of a recessed porch, enlarged vigas, rock pillars on massive bases and cobble coursing are now in the geometry/code and partly legible, so features rise, but the shed roof behind parapets and plain stone-toned walls still dominate as one block. Openings are regular yet sparse; assumptive identity must stay flagged.

### Regression / detail check
Vs stage-3: no window-regularity regression; cobble bands are evidence-based but stripe-like at render scale. Silhouette check: parapets/vigas present, no signage lettering (acceptable), no invented dormer/chimney detail.
