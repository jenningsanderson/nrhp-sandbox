---
nrhp_ref: '92000255'
name: Bray--Valenzuela House
state: arizona
county: pima
city: Tucson
address: 203 N. Grande Ave.
gers_id: b8d71b59-e225-46a4-b784-93c8291142de
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest'
lon: -110.98926513
lat: 32.22361562
eave_height_m: 4.7
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000255
sculpt: sculpt.py
anchor:
  lon: -110.98926513
  lat: 32.22361562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e47e2ce94dbf5bc054e81780a11c404071b43e4052bf5bc07eaf7cf1a01c404029c0c12852bf5bc0ccf6d7e19e1c40401228075850bf5bc0a9d83d1e9f1c4040fbce2f4a50bf5bc00971e5ec9d1c40408531d8c34dbf5bc09787f13f9e1c4040e47e2ce94dbf5bc054e81780a11c4040
  bbox:
  - -110.9893952
  - 32.2235695
  - -110.9891214
  - 32.2236786
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000255 — Bray--Valenzuela House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1917 Prairie-style buff-brick house, parapet silhouette broken into stepped masses highest over living room, egg-pattern frieze, projecting visor roof on ornamental brackets, broad multipane/picture windows and French doors on Grande Ave east facade, flat roof, 1475sqft original, sensitive tan-brick rear addition 1988 included in footprint west.

## Match decision

nearest 13.9m area 233.0m2 west of point (front east to Grande, rear addition west); score 26.1 assumptive nearest <=25m, identity_held. Chosen GERS `b8d71b59-e225-46a4-b784-93c8291142de` v2, score 26.1, dist 13.9 m,
area 233.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.98926513, 32.22361562), never the NRHP point (-110.98897421399994, 32.22356661500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5×24 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3.5/3.5/4/2.5, assumptive identity cap unfixable): chimney removed (not in Section 7 nomination text); raised living room rebuilt as stepped parapet silhouette (front panel + stepped side cheeks, pale flat roof at eave behind), not a rooftop box. Regression vs stage-3: visor roof/brackets, frieze, urns, broad windows/French doors unchanged.

Palette wall [0.76, 0.62, 0.44, 1] / roof [0.48, 0.4, 0.32, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture brick.
Heights eave 4.7 m / total 5.8 m — Eave 4.7m/total 5.8m: stepped parapet masses, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 92000255 Bray--Valenzuela House

Scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: assumptive nearest identity (26.1, 13.9 m); footprint capped despite stepped-mass model
footprintProblem: wrong-building

## Critique
Stepped parapet masses highest over living room, visor roof on brackets, frieze band, broad front windows/French doors, terrace urns, flat roofs and buff-brick palette match Section 7/photo; rear addition lower. Chimney is not in the Section 7 summary — verify against photos or remove. Raised mass reads as a rooftop box rather than parapet silhouette.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: urns/visor documented, openings regular, dark glass; bowties painter-sort. Flat roofs pale inset; no dormer/signage invented; chimney flagged unevidenced in text summary.

## Re-judge (stage-5 candidate, independent)

Final scores: 4/3.5/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: assumptive nearest identity (26.1, 13.9 m); footprint capped despite the corrected stepped-parapet model
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Unevidenced chimney is removed (absent from Section 7 text) and the raised living room now reads as a stepped parapet silhouette with front panel and stepped side cheeks, pale flat roof at eave behind, not a rooftop box. Visor roof on brackets, frieze band, broad front windows/French doors, terrace urns and buff-brick palette match Section 7/photo. Mean reaches the bar but footprint fit below 3 keeps it HELD; identity cap unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, chimney removal and parapet rebuild improve silhouette with no opening-rhythm loss; bowties painter-sort. No dormer/signage invented.
