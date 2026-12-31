---
nrhp_ref: '86001114'
name: AT & T Building
state: arizona
county: mohave
city: Kingman
address: Pine and Third Sts.
gers_id: a621a70f-775f-4a1e-8412-048f8e34f271
overture_version: 2
status: finished
held_reason: null
lon: -114.05446582
lat: 35.19277762
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001114
sculpt: sculpt.py
anchor:
  lon: -114.05446582
  lat: 35.19277762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d908c4eb7a835cc0f9f5436cb09841400da0843e7d835cc04679e6e5b098414037d77ad07d835cc05c300274a9984140cd9f257e7b835cc07aed88f9a8984140d908c4eb7a835cc0f9f5436cb0984140
  bbox:
  - -114.0545541
  - 35.1926567
  - -114.0543775
  - 35.1928985
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001114 — AT & T Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1930s Spanish Colonial Revival AT&T office, 2 stories 50x80ft, concrete, gable Spanish-tile roof flush eaves, multi-light discrete windows, offset single door with 4 small 4-lite windows in top, medallion over door, lights flanking, Deco detailing entry/over windows, ornament between front windows. Form+photo read/viewed.

## Match decision

Chosen GERS `a621a70f-775f-4a1e-8412-048f8e34f271` v2, score 25.6, dist 14.4 m,
area 329.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Named 'AT&T' candidate 329m2 dist14.4m score25.6: exact name convergence (score below 34 but identity defensible), identity_held.
Anchor = footprint ring vertex-mean (-114.05446582, 35.19277762), never the NRHP point
(-114.05425834399995, 35.19262730300005). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.3×13.0 m block on footprint axes (u at 82.8°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): offset Deco entry scaled up with pilasters, lintel, stepped crest, enlarged medallion and flanking lights, ornament panels between front windows enlarged. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 6.8 m / total 8.8 m from form stories + photo proportion.
Palette wall [0.84, 0.78, 0.68, 1] / roof [0.62, 0.36, 0.26, 1] / accent [0.4, 0.3, 0.24, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001114 AT & T Building (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: offset Deco entry, medallion and ornament are too small to read
footprintProblem: none

## Critique
Spanish-tile gable roof colour/form and concrete massing are the strongest material read in this tranche; exact-name AT&T candidate supports identity despite score 25.6. Multi-light window rhythm is regular; entry lights/Deco detailing between front windows need scale-up.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: multi-light window rhythm remains generic and footprint identity rests on exact-name candidate at score 25.6
footprintProblem: none

### Critique
Offset Deco entry scaled up with pilasters, lintel, stepped crest, enlarged medallion and flanking lights, plus enlarged ornament panels between front windows, now read at model scale. Spanish-tile gable roof colour/form and concrete massing remain the strongest material read in the tranche.

### Regression / detail check
Vs stage-3: clear detail improvement, windows regular, no added unevidenced ornament beyond documented Deco elements. Entry/medallion silhouette checked; no signage issue.
