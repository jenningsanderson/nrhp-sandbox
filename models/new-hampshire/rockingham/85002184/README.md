---
nrhp_ref: 85002184
name: Moses--Kent House
state: new-hampshire
county: rockingham
city: Exeter
address: 1 Pine St.
gers_id: 7d8fe94d-275e-4ebe-8534-905991b989ee
overture_version: 1
status: held
lon: -70.95499335
lat: 42.976916737
eave_height_m: 8
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002184
sculpt: sculpt.py
anchor:
  lon: -70.95499335
  lat: 42.976916737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008c3b94571dbd51c028be350b0f7d45405bdfd1101fbd51c02f1114e40c7d454061889cbe1ebd51c0ee974f560c7d4540fcd698211fbd51c07795ffda0b7d4540cddfcecf1ebd51c05f9be84e0b7d4540c0cfb87020bd51c055dff945097d4540d2e1218c1fbd51c03ea363bd077d4540e03f27ce1bbd51c04dce9a690c7d45408c3b94571dbd51c028be350b0f7d4540
  bbox:
  - -70.955105
  - 42.9767987
  - -70.9548221
  - 42.9770216
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002184 — Moses--Kent House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: confident exact-name.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1868/1901 French Second Empire/Italianate 2.5-story scored wood ashlar, L-plan, 3.5-story tower at wing intersection east facade, steep canted grey slate scallop mansard deck cornice, peaked paired dormers, dentil/bracket cornice, 3 brick chimneys, bowed 2-bay porch balustrade deck 7 steps, tall hooded windows blinds, tower curvilinear mansard + copper pyramidal roof finial, north telescoping wing/kitchen ell, south monumental brick chimney/polygonal bay. Photo east facade viewed.

## Match decision

Chosen 7d8fe94d name-sim1.00 'Moses-Kent House' score43.3 dist21.7m 224.6m2; margin over far named houses. Confident.
Anchor = footprint ring vertex-mean (-70.95499335, 42.976916737), never the NRHP point (-70.95455688999994, 42.97690565700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -49.7deg, 12x24m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 8 m / total 13.5 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): Dark slab outside footprint replaced by polygonal bay (faceted, windowed, capped) + monumental brick chimney on wall line; long north wing fenestrated both faces and end; two-tier canted mansard; tower finial added.

## Judge reviews

# Judge review — 85002184 Moses--Kent House
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 3/3/3/3/4 = 3.20
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: A dark full-height slab outside the footprint on the east side stands in for the south brick chimney/polygonal bay, and the long north wing is blank; model bay/chimney properly and fenestrate the wing.
footprintProblem: none

L-plan, 3.5-story tower at the wing intersection, dormered mansard-like roof, bowed-porch substitute with columns/rail/steps are recognisable.
Mansard is a plain hip roof, tower cap a plain pyramid without curvilinear mansard, copper roof or finial.
Tall hooded windows and blinds are simplified; wing elevations have no windows at all in the render.
Scored-ashlar grey-brown walls and grey slate palette are plausible; exact-name match, footprint largely followed except tower/slab protrusions.
Identity confident by exact name.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Tower cap is still a plain slate pyramid (no curvilinear mansard/copper roof) and the monumental chimney is grey roof-mat, with only two of three brick chimneys modelled.
footprintProblem: none
Improvement vs prior 3.20: faceted windowed polygonal bay + wall-line chimney replace the dark slab outside the footprint, long north wing fenestrated both faces, two-tier canted mansard and tower finial added.
No regression: wing/bay window rhythm regular, silhouette details evidenced. Dormers only on west/north slopes; porch slab crosses the tower front.
