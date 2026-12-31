---
nrhp_ref: '93000287'
name: Mulvenon Building
state: arizona
county: yavapai
city: Prescott
address: 230 W. Gurley St.
gers_id: 36e729ff-da5b-4022-9aa4-43f73ab2fc75
overture_version: 2
status: held
held_reason: 'identity_held: merged footprint, sub-block placement inferred'
lon: -112.47185908333334
lat: 34.54222206666667
eave_height_m: 7.5
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000287
sculpt: sculpt.py
anchor:
  lon: -112.47185908333334
  lat: 34.54222206666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003ff8f5e8321e5cc0acbe04b86a4541402077b6ec351e5cc023371ec76a45414097efcffb351e5cc01bc121af62454140880fecf82f1e5cc02dd0ee90624541409a35c2ec2f1e5cc053c1f23169454140fe367aeb321e5cc0ca390c41694541403ff8f5e8321e5cc0acbe04b86a454140
  bbox:
  - -112.4720449
  - 34.5420705
  - -112.4716751
  - 34.5423211
publishable: false
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: merged footprint, sub-block placement inferred'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000287 — Mulvenon Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1901 Mulvenon Building: 2-story brick two-part commercial block, 50x60 ft, flat roof with parapet, symmetrical street front around prominent central arch entrance, large storefronts, upper central single + paired double-hung windows each side, dentil brick banding, stepped parapet, striped canvas awnings. Photo p.1 viewed: dark brick, striped awnings, central arch.

## Match decision

Chosen GERS `36e729ff-da5b-4022-9aa4-43f73ab2fc75` v2, score 31.8, dist 8.2 m,
area 835.8 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 31.8, 8.2m, 836m2 merged L footprint; documented 50x60ft building modelled as west sub-block inside outline with front on north wall, not bbox.
Margin vs next listed candidate score: 12.3. Anchor = footprint ring
vertex-mean (-112.47185908333334, 34.54222206666667), never the NRHP point [-112.47213077499998, 34.54232607100005].
Identity flag: awaiting judge; identity_held: merged footprint, sub-block placement inferred.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 0°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

Heights eave 7.5 m / total 8.4 m from nomination
stories/dimensions and photo proportion. Palette wall [0.42, 0.22, 0.18, 1], roof
[0.3, 0.28, 0.26, 1], accent [0.92, 0.9, 0.84, 1], texture brick — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 93000287

Scores: 4/4.5/4/4/3 = 3.90
Verdict: PASS
Largest discrepancy: 836 m2 merged L footprint: the correct 50x60 ft sub-block is inferred inside a much larger outline, so placement is not footprint-verified
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Sub-block dimensions match 50x60 ft; symmetrical front with central arch entrance, large storefronts, upper central + paired windows, dentil/stepped parapet bands and awning slabs match photo. Dark brick palette correct; awnings are plain slabs, not striped canvas, and side/rear windows are inferred.

Regression/detail check: Front bay rhythm is regular and symmetrical; awnings/sign band do not invent lettering, no chimney/dormer added. Side openings are generic but not irregular.
