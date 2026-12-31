---
nrhp_ref: '79000414'
name: Muheim House
state: arizona
county: cochise
city: Bisbee
address: 207 Youngblood Ave.
gers_id: c432bddd-c1c7-4e2d-ac0f-329272a178ba
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.91280733
lat: 31.44629267
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000414.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000414.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000414
sculpt: sculpt.py
anchor:
  lon: -109.91280733
  lat: 31.44629267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000046949b4d6c7a5bc05a75673744723f400a7ceafd6b7a5bc05467ff4d39723f40ed3a657f6a7a5bc0b32781cd39723f40232015b56a7a5bc0a97a432b41723f40295316cf6a7a5bc08fb63bb544723f4046949b4d6c7a5bc05a75673744723f40
  bbox:
  - -109.9128603
  - 31.4461869
  - -109.9127501
  - 31.4463609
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

# 79000414 — Muheim House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Irregular-plan one-story frame house, cross-gable roof, cone-roofed circular tower (9ft diameter parlor) skirted by 8ft semicircular porch with turned posts/ornamental brackets, vertical wainscoting at porch, projecting front porch. Photos 1-2 viewed. Tower top was removed in 1960s per nomination; modelled as documented original cone.

## Match decision

Chosen GERS `c432bddd-c1c7-4e2d-ac0f-329272a178ba` v1, score 31.0, dist 27.2 m,
area 160.9 m², name 'Muheim Heritage House', sources ['OpenStreetMap']. Named 'Muheim Heritage House' footprint chosen (27.2m, 160.9m2) over nearer unnamed footprints (0.2m/129.8m2 and 7.2m/74.9m2) by name convergence; identity_held, duplicate-claim risk flagged.
Anchor = footprint ring vertex-mean (-109.91280733, 31.44629267), never the NRHP point
(-109.91310510899996, 31.44648047700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 18.5×8.7 m on footprint axes
   (u at -84.4°, offset (2.1,0.0) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): circular tower pushed to front corner and raised (cone above lowered cross-gable roofs), semicircular porch deck/columns/brackets enlarged; front openings moved onto modelled cross-wing walls (were partly on bbox). Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 3.6 m / total 5.6 m from nomination form and photo proportion.
Wall [0.92, 0.89, 0.82, 1], roof [0.42, 0.38, 0.34, 1], accent [0.55, 0.48, 0.4, 1], texture wood.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 79000414 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: circular cone-roofed tower and semicircular porch are buried behind oversized cross-gable roofs instead of reading as the house's signature front feature
footprintProblem: none

## Critique
Cross-gable frame house, circular tower with cone, porch attempt and pale wood palette match nomination/photos; named Muheim Heritage House footprint chosen over nearer unnamed ones, identity still held. Openings sparse, turned posts/brackets/wainscoting absent, tower top restoration to original cone is documented.

## Regression/detail check
Cone is correctly a tower roof, not a spire/statue; regression is silhouette legibility and sparse regular windows.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: semicircular porch is not legible in the render and cross-gable roofs still dominate the one-storey house
footprintProblem: none

### Critique
Circular cone-roofed tower is now raised/prominent at the front corner with enlarged semicircular porch deck/columns/brackets, and front openings sit on modelled walls. Turned posts/wainscoting remain simplified, openings sparse, pale wood palette approximate; named-footprint identity held. Tower cone is the documented original restoration.

### Regression/detail check
Tower/porch enlargement is evidence-based, no regression; windows regular where present, cone silhouette correct (not a spire), no signage/chimney issue.
