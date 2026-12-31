---
nrhp_ref: '86001116'
name: Brown, Duff T., House
state: arizona
county: mohave
city: Kingman
address: 524 E. Oak St.
gers_id: c8ec88c5-8125-4312-b022-911402660fb6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04939418
lat: 35.19051063
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001116
sculpt: sculpt.py
anchor:
  lon: -114.04939418
  lat: 35.19051063
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002c6112d32a835cc02edc5e775f9841406221849128835cc05270c2ce5e984140bc838e0c28835cc0d913138a639841402101481229835cc0c12d69d663984140d3f0d2f228835cc06d9f9ff3649841400213132f2a835cc061f1e54f659841402c6112d32a835cc02edc5e775f984140
  bbox:
  - -114.0494888
  - 35.1903933
  - -114.0493194
  - 35.1905918
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001116 — Brown, Duff T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1911 Bungalow wood house 40x30ft, medium gable asphalt shingles open diagonal-cut eaves deep overhangs, wide clapboard/shingles flared base, 18/1 double-hung with sidelites paired+discrete, central entry, concrete porch 3 steps tapered wood columns on concrete posts+balustrades, low shed dormer front slope, stickwork/gable brackets/rafter ends, stone yard wall. Form address 541 E Oak vs NRHP 524 E Oak noted. Form+photo read/viewed.

## Match decision

Chosen GERS `c8ec88c5-8125-4312-b022-911402660fb6` v4, score 30.1, dist 9.9 m,
area 233.0 m², sources Microsoft ML Buildings.
Nearest 233m2 dist9.9m score30.1 assumptive <=25m identity_held; footprint larger than 40x30ft (porch/garage merged likely). Church candidate rejected (name).
Anchor = footprint ring vertex-mean (-114.04939418, 35.19051063), never the NRHP point
(-114.04923230399999, 35.19043180600005). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.1×12.7 m block on footprint axes (u at 79.8°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): 40x30ft core modelled at documented size with merged porch/garage remainder lowered as side volumes, flared base, clapboard lines, 18/1 windows with sidelites, brackets/stickwork; porch narrowed to core, openings on core walls. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 3.9 m / total 6.4 m from form stories + photo proportion.
Palette wall [0.66, 0.6, 0.52, 1] / roof [0.45, 0.42, 0.4, 1] / accent [0.32, 0.27, 0.22, 1], texture clapboard, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001116 Brown, Duff T., House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 233 m2 footprint is roughly double the documented 40x30 ft house
footprintProblem: merged

## Critique
Medium gable, low shed dormer, concrete porch with tapered columns and deep overhangs are bungalow-correct, but merged porch/garage footprint inflates massing; 18/1 windows with sidelites, stickwork/brackets and flared shingle base are generic/absent. Address discrepancy (541 vs 524 E Oak) keeps identity held.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: 233 m2 merged footprint remains roughly double the documented 40x30 ft house, with oversized low side slabs; address discrepancy keeps identity held
footprintProblem: merged

### Critique
Documented core modelled at size with flared base, clapboard lines, 18/1 windows with sidelites and brackets/stickwork improves openings/features, and merged porch/garage remainder is lowered. In render the side volumes read as large flat slabs flanking the bungalow, so massing/footprint fit do not recover.

### Regression / detail check
Vs stage-3: window rhythm regular and documented; side-slab massing is a regression in silhouette. Dormer/porch/bracket details present in kind.
