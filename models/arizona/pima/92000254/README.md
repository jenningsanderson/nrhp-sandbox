---
nrhp_ref: '92000254'
name: Copper Bell Bed and Breakfast
state: arizona
county: pima
city: Tucson
address: 25 N. Westmoreland Ave.
gers_id: ce4e66e1-f482-44a6-9702-e852447cd04a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: duplicate resolved, annex north excluded'
lon: -110.99319915
lat: 32.22110375
eave_height_m: 6.9
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000254
sculpt: sculpt.py
anchor:
  lon: -110.99319915
  lat: 32.22110375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000086bd9a4d91bf5bc053fdef2d511c4040c11a67d391bf5bc077499c15511c4040aa656b7d91bf5bc06e3df9aa4b1c4040fdc2860291bf5bc08cb2c8c04b1c4040098849b890bf5bc0e8c7ba13471c4040755b7dd08ebf5bc0cadc216a471c40404c4ffd288fbf5bc079138dff4c1c4040f24817f68fbf5bc0e525a4da4c1c404063ea533390bf5bc05a78a8b7501c40408cc2894391bf5bc036d0d787501c404086bd9a4d91bf5bc053fdef2d511c4040
  bbox:
  - -110.9932755
  - 32.2209191
  - -110.9930917
  - 32.2212274
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: duplicate resolved, annex north excluded'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000254 — Copper Bell Bed and Breakfast

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. Copper Bell/Las Piedras: two-story vesicular basalt house, original one-story purplish stone with massive arched front porch wrapping to south porte-cochere, 1927 second story of lighter smaller stone projecting over porch, mosaic stone band at old parapet, low hipped Spanish-tile roof, wood double-hung windows, five radiating entry steps, annex/residence north excluded.

## Match decision

score 38.7 dist 1.3m area 343.8m2 east stone house; duplicate claim by Boudreaux resolved to west footprint (see 92000253); modelled main house south portion, annex north excluded, identity_held complex. Chosen GERS `ce4e66e1-f482-44a6-9702-e852447cd04a` v2, score 38.7, dist 1.3 m,
area 343.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.99319915, 32.22110375), never the NRHP point (-110.99321960099996, 32.22122131400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26×15.5 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3.5/3.5/3.5/2.5, complex/annex footprint cap unfixable): modelled bbox shrunk 26x15.5 m -> 22x13.5 m (310 m2 incl. porch, within 343.8 m2 footprint area; anchor/GERS unchanged); porte-cochere opened on stone piers with arch opening (not solid terrace mass); lighter second-story stone read at eave band. Regression vs stage-3: hip tile roof, arched porch, mosaic band, two-tier windows unchanged.

Palette wall [0.42, 0.36, 0.34, 1] / roof [0.6, 0.3, 0.17, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stone.
Heights eave 6.9 m / total 9.2 m — Eave 6.9m/total 9.2m: two stories + low hip tile roof, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 92000254 Copper Bell Bed and Breakfast

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint includes the north annex/residence (excluded) and modelled 26x15.5 m bbox exceeds the 343.8 m2 footprint area; complex fit capped
footprintProblem: complex

## Critique
Two-story basalt house, low hipped Spanish-tile roof, arched front porch wrapping toward porte-cochere, mosaic band at old parapet, entry steps and two-tier windows are legible. Second story is not lighter smaller stone (single wall palette), porte-cochere is a flat terrace mass, and annex exclusion leaves footprint fit unresolved.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: porch attached, arches regular, dark glass; bowties painter-sort. Hip intact; no unevidenced chimney/dormer/signage. Palette stone/tile documented in sculpt.py.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint includes the north annex/residence (excluded); complex fit capped despite the modelled bbox now fitting within the footprint area
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Modelled bbox shrunk to 22x13.5 m (310 m2 incl. porch, within the 343.8 m2 footprint), porte-cochere is open on stone piers with an arch opening rather than a solid terrace mass, and a lighter second-story stone read is added at the eave band. Two-story basalt house, low hipped Spanish-tile roof, arched front porch, mosaic band, entry steps and two-tier windows remain legible. Annex exclusion keeps the complex cap.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, hip roof/porch/mosaic band unchanged and porte-cochere opened without new mass; arches regular, bowties painter-sort. No unevidenced chimney/dormer/signage.
