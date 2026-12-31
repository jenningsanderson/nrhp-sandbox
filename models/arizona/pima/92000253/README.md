---
nrhp_ref: '92000253'
name: Boudreaux--Robison House
state: arizona
county: pima
city: Tucson
address: 101 N. Bella Vista Dr.
gers_id: 049e050e-cee8-4110-950b-51f32dc85952
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: duplicate-GERS reassignment to west stone house'
lon: -110.99336146
lat: 32.2210602
eave_height_m: 6.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000253
sculpt: sculpt.py
anchor:
  lon: -110.99336146
  lat: 32.2210602
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000004a12dfe492bf5bc0ccc3f81f4f1c4040ae19cf5694bf5bc06c5f9be84e1c40403da6a43d94bf5bc008ce740a4d1c4040fc8804f893bf5bc002c985144d1c4040a26eb1ec93bf5bc0eb724a404c1c40408b46883c93bf5bc08665225b4c1c404020d84c1993bf5bc051723dc0491c4040ba3d528e93bf5bc01cbb9fae491c40406123ff8293bf5bc070a58dd9481c40409750662893bf5bc0525ed0e7481c40401abc541193bf5bc0be761f36471c404098288c7791bf5bc058970975471c40402151b2e691bf5bc0e3bd0fac4f1c404091ef52ea92bf5bc09091a2844f1c40404a12dfe492bf5bc0ccc3f81f4f1c4040
  bbox:
  - -110.9934289
  - 32.2209232
  - -110.9932536
  - 32.2211814
publishable: false
footprint_problem: wrong-building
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
    noted, iteration continues; identity_held: duplicate-GERS reassignment to west
    stone house'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000253 — Boudreaux--Robison House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. c.1908 two-level vesicular basalt (malapai) house, uncoursed rubble stone walls 18in, flat composition roof, main entrance east up stone stairs to 12x15ft covered porch on massive stone columns with arched openings, stone arches over entry/windows, lower level partly subterranean, 1929 additions doubling top floor to about 2000sqft, wood double-hung windows.

## Match decision

DUPLICATE GERS resolved: top candidate ce4e66e1 shared with Copper Bell; Boudreaux reassigned to west footprint 049e050e area 294.0m2 dist 15.1m (west of Copper Bell, Bella Vista side, top-floor size convergence); identity_held. Chosen GERS `049e050e-cee8-4110-950b-51f32dc85952` v2, score 24.9, dist 15.1 m,
area 294.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.99336146, 32.2210602), never the NRHP point (-110.99311347999998, 32.221131091000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24×14 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3.5/3.5/3.5/2.5, duplicate-GERS reassignment cap unfixable): stone porch cap pale trim not dark slab; two-level division made legible with terrace-level stone band and added lower-level front/rear windows. Regression vs stage-3: basalt massing, arched porch/upper windows, steps, pale flat roof unchanged.

Palette wall [0.36, 0.33, 0.3, 1] / roof [0.34, 0.32, 0.3, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stone.
Heights eave 6.6 m / total 7.4 m — Eave 6.6m/total 7.4m: two levels on slope + flat parapet, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 92000253 Boudreaux--Robison House

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: duplicate-GERS reassignment to the west stone house (24.9, 15.1 m) is unverified; identity capped
footprintProblem: wrong-building

## Critique
Two-level dark basalt mass, flat roof, east stone porch on massive columns with arched openings, entry stairs, arched upper windows and lower terrace match the description. Stone palette in sculpt.py (renderer beige). Porch roof is dark/flat and upper/lower level division is generic; 1929 addition extent inferred.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: porch attached/legible, steps attached, flat roof pale inset, dark glass; bowties painter-sort. No unevidenced chimney/dormer/signage. Arched openings regular.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: duplicate-GERS reassignment to the west stone house (24.9, 15.1 m) is unverified; identity capped
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Stone porch cap is now pale trim not a dark slab, and the two-level division reads via the terrace-level stone band plus added lower-level front/rear windows. Two-level basalt mass, flat roof, east stone porch on massive columns with arched openings, entry stairs and arched upper windows match Section 7; 1929 addition extent still inferred. Reassignment cap unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, porch/steps attached and legible, arched openings regular, bowties painter-sort. No unevidenced chimney/dormer/signage.
