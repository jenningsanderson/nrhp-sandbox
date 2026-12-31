---
nrhp_ref: 75000128
name: Weston Observatory
state: new-hampshire
county: hillsborough
city: Manchester
address: Oak Hill, Derryfield Park
gers_id: b00f6bb8-3861-4ba3-a3f9-ef1758d845ae
overture_version: 1
status: finished
lon: -71.438802021
lat: 43.001137879
eave_height_m: 17.3
total_height_m: 22.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000128
sculpt: sculpt.py
anchor:
  lon: -71.438802021
  lat: 43.001137879
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000fb6e5fac14dc51c0c999dcde248045404f56b19d14dc51c017ef6c3425804540963325a314dc51c02283818c258045403d47e4bb14dc51c0871ae0dd2580454084526ae514dc51c04cba771e26804540efd7ae1a15dc51c0c96592472680454037fa3d5615dc51c0ab1ed555268045407e1ccd9115dc51c034a6bb46268045401f42a6c615dc51c08d7bf31b26804540d18d55ef15dc51c0341c85da25804540e3e13d0716dc51c0cf8426892580454095ffda0b16dc51c0c3f01131258045401e87c1fc15dc51c00b5b58dc24804540dd9733db15dc51c0e17f869224804540844fceab15dc51c0ac9ad65c24804540310c587215dc51c0e728514024804540542af23515dc51c0e728514024804540cc46e7fc14dc51c0415aad5d24804540a89e16cd14dc51c00bff339424804540fb6e5fac14dc51c0c999dcde24804540
  bbox:
  - -71.4388456
  - 43.0011063
  - -71.4387583
  - 43.0011699
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000128 — Weston Observatory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 3/4/2/4/5 = 3.6 HELD; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1897 five-story eight-sided gray granite uncoursed tower, walls taper above heavy cornice at top of first story, west entrance smooth granite lintel WESTON, spiral stair, roofed open observation platform railed, roof on 8 slim metal posts, small 8-sided cupola, rectangular windows tiers of 3 on every other side reflecting stair, massive base blocks, moulded cornice+plain frieze below platform copper-sheathed as platform roof/cupola. Photo viewed.

## Match decision

confident: score62.6 dist2.4 name-sim1.00 Weston Observatory, 7.1x7.0m octagonal footprint; rejected Oak Hill Reservoir 5502m2. Chosen GERS `b00f6bb8-3861-4ba3-a3f9-ef1758d845ae` v1, score 62.6,
dist 2.4 m, area 38.5 m². Anchor = footprint ring vertex-mean
(-71.438802021, 43.001137879), never the NRHP point [-71.43875037499998, 43.00110005200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (frame u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, steps, finials/clocks as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Diameter rail chord replaced with eight-segment perimeter platform railing; double-stacked cupola replaced with shallow octagonal cap (total 24.2 -> 22.9 m); tower walls now taper (r3.3 at first-story cornice to r2.85 at platform) with tier windows seated on tapered faces.

Heights eave 17.3 m / total 24.2 m from nomination
form/story count and photo proportion (documented tower heights where stated).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 75000128 Weston Observatory
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 3/4/2/4/5 = 3.6
Verdict: HELD
Largest discrepancy: Replace the straight rail chord across the platform with a perimeter railing and remove/shrink the double-stacked cupola to the photo's shallow octagonal cap.
footprintProblem: none

Octagonal granite tower, tiered windows on alternate faces, west door, cornice bands, posts and copper-green roof match the nomination/photo in outline; footprint is confidently the 7.1x7.0 m octagon.
Silhouette is stepped prisms, not walls tapering above the first-story cornice, and cone+cylinder+cone above the platform makes the top far taller/heavier than the small cupola shown.
The single rail segment runs across the platform diameter rather than around it, a clear feature regression; WESTON lintel is only a plain box.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Platform roof/cupola assembly is still slightly heavy vs the photo's small octagonal cap, and WESTON lintel remains a plain box.
footprintProblem: none
Eight-segment perimeter railing replaces the diameter chord, cupola is now a shallow octagonal cap, and walls taper above the first-story cornice with tier windows seated on the tapered faces.
No regression vs stage 3: window tiers stay regular, silhouette now matches the photo's tapering granite tower.
Clear improvement vs prior 3.60; pass bar met in every category.
