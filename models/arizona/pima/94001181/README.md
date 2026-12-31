---
nrhp_ref: '94001181'
name: El Encanto Apartments
state: arizona
county: pima
city: Tucson
address: 2820 E. Sixth St.
gers_id: a09f8db7-371a-444f-818d-3642852fab78
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: complex, principal block only, point offset'
lon: -110.92357459
lat: 32.22197261
eave_height_m: 6.3
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001181
sculpt: sculpt.py
anchor:
  lon: -110.92357459
  lat: 32.22197261
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000011fe45d018bb5bc025bf8fb4651c404005f467e418bb5bc009bbcdc06d1c40407b38375c1abb5bc00fc0bcb66d1c40409f9bec551abb5bc094d85a046b1c40409318a99c1bbb5bc02e9d20fb6a1c404033f9669b1bbb5bc029e0e8746a1c4040032d13341cbb5bc07cde43786a1c404009771d601cbb5bc0e71e6d776a1c40403f17b25f1cbb5bc01719d3026a1c4040b05cca541cbb5bc09588a6a2671c404080a77fff1cbb5bc0180b9e9d671c40403fe603021dbb5bc02457fb85681c4040dfa9807b1ebb5bc02a5cea7b681c4040a3edf3731ebb5bc03dd34b8c651c404011fe45d018bb5bc025bf8fb4651c4040
  bbox:
  - -110.9237355
  - 32.221849
  - -110.9233895
  - 32.2220994
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: complex, principal block only, point
    offset'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001181 — El Encanto Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1940 El Encanto Apartments, Monterey Style one/two-story complex around three courts, painted brick walls, low-pitched gable cedar-shake roofs with exposed rafters, deep porches/balconies all units, metal casement windows with wood shutters, wood stairs to second-story porches; modelled largest south/central two-story block only.

## Match decision

NRHP point bogus ~350m north; six polygon-overlap footprints in complex, chosen largest 543.3m2 bbox 33x28m south block; identity_held complex, other blocks/courts excluded. Chosen GERS `a09f8db7-371a-444f-818d-3642852fab78` v3, score 30.0, dist 335.5 m,
area 543.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.92357459, 32.22197261), never the NRHP point (-110.92336733828067, 32.225133966502916).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32×20 m modelled block on footprint axes
   (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3/3/3.5/3.5/2.5, complex cap unfixable; only largest block modelled): balconies shallowed 4 m -> 2.6 m (walls moved out), balcony roof slab raised/inset clear of upper windows, columns between openings, wood vigas on wall under eave (not floating on balcony edge), court stairs to balcony added. Regression vs stage-3: gable shake roof, casement/door rhythm unchanged.

Palette wall [0.9, 0.87, 0.8, 1] / roof [0.45, 0.38, 0.3, 1] / dark-glass accent [0.08, 0.12, 0.13, 1], texture brick.
Heights eave 6.3 m / total 8.0 m — Eave 6.3m/total 8.0m: two stories + low gable shake roof, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 94001181 El Encanto Apartments

Scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: only the largest south/central block of the three-court complex is modelled; NRHP point is ~350 m off and other blocks/courts are excluded
footprintProblem: complex

## Critique
Two-story Monterey block, low gable shake roof, deep balconies both sides with columns/rails, regular casement/door rhythm and painted-brick palette follow the description/photo. Balcony roof slabs and columns obscure openings, vigas are placed on the front balcony edge (floating dots), and court-facing unit variation/stairs/shutters are absent. Complex fit capped.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: balconies attached/legible, gable intact, dark glass; bowties painter-sort. No unevidenced chimney/dormer/signage. Bbox openings behind balcony slabs scored from sculpt.py.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: only the largest south/central block of the three-court complex is modelled; NRHP point is ~350 m off and other blocks/courts are excluded
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Balconies shallowed from 4 m to 2.6 m with walls moved out, balcony roof slab raised/inset clear of upper windows, columns between openings, wood vigas on the wall under the eave (not floating on the balcony edge), and court stairs added; openings now read behind the balconies in both views. Two-story Monterey block, low gable shake roof, regular casement/door rhythm and painted-brick palette follow Section 7/photo. Complex cap unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, balcony obscuring fixed with no rhythm loss; balconies/stairs attached, gable intact, bowties painter-sort. No unevidenced chimney/dormer/signage.
