---
nrhp_ref: 78000213
name: Mount Washington Hotel
state: new-hampshire
county: coos
city: Bretton Woods
address: Off US 302
gers_id: 586151a3-cf2b-4172-8662-93213e96fe5b
overture_version: 1
status: held
lon: -71.4391348
lat: 44.2571267
eave_height_m: 17.0
total_height_m: 29.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000213
sculpt: sculpt.py
anchor:
  lon: -71.4391348
  lat: 44.2571267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002e0000001de38a8b23dc51c048426cfafd204640bbf083f329dc51c046a055c1032146400d45cbcb2bdc51c089737918ff204640b1f84d6125dc51c0c25664cff9204640cc947b2620dc51c073147bc3d8204640144a157b1edc51c0088c9a54d92046402026e1421edc51c0a33cf372d820464003f9c89c1ddc51c04a534ec5d7204640b61902db1cdc51c03eed4b91d7204640da3a38d81bdc51c00fc5d3e1d7204640e6a3d6451bdc51c0f01bba34d9204640da54dd231bdc51c0e9e280a7da2046406954e0641bdc51c05479967bdc2046406b63ec8417dc51c0882afc19de204640bfac9a3116dc51c01ba7d71cd6204640ae75f39e14dc51c07a956bc0d62046406079eb5715dc51c079133246da20464035a039460ddc51c0b3672a1fdd2046409477c4d70ddc51c03a9be9b9e02046403a2cc36e0edc51c004b63984e02046400413c9a10fdc51c083ec061be8204640b5e276c311dc51c0cbfa287ee720464062b6099c11dc51c007472465e6204640ddc545ff15dc51c0e4d29dcce42046403ca06cca15dc51c0df2f0b92e320464071372d1d18dc51c0c735f405e3204640354d8ef117dc51c0b65a71bbe1204640ab60af0b1adc51c09f0436e7e0204640ab5d13d21adc51c0cd34ab88e4204640634ff16e1bdc51c08406ac66e72046404b8050cd1bdc51c0c4bbb77dea2046400f7c0c561cdc51c0e09ae040ed2046405611c9eb1cdc51c0a376bf0af02046402df1db6b1cdc51c0e4935f50f020464093a57b421bdc51c0d2f4238ff120464016fa60191bdc51c09cf5ce0df2204640b14bf9b51adc51c0fb9bab41f320464069caa9f81adc51c0e86c01a1f52046403f8d7bf31bdc51c058642ab3f7204640eb71df6a1ddc51c0f89d70c0f82046408b32c0aa1fdc51c08d2f359df82046408aa5ed0420dc51c0bb1d2b42fb2046402e6ddd721adc51c0664aeb6f09214640f77bbd561ddc51c0004bf8ef0b214640b9d8fedf22dc51c019ece126fe2046401de38a8b23dc51c048426cfafd204640
  bbox:
  - -71.4401731
  - 44.2565342
  - -71.4383102
  - 44.2581768
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; held (coos-0): identity confident (named Omni Mount Washington
  Resort, 7721m2 Y-plan); complex wing/junction roofs overlap as merged hip planes,
  verandas token slabs, towers overshoot footprint bumps (JUDGE)'
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; held (coos-0): identity confident (named Omni Mount
    Washington Resort, 7721m2 Y-plan); complex wing/junction roofs overlap as merged
    hip planes, verandas token slabs, towers overshoot footprint bumps (JUDGE)'
  sculptor_agent: 96a67e14-539c-4893-a3c9-17b0fa3efe3a
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000213 — Mount Washington Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Large wood-frame Y-shaped Spanish-Renaissance hotel 1900-02, two five-story octagonal towers, ~236 rooms, four floors above lobby + one below, porch completely around, porte-cochere west, white clapboard, dark hipped roofs, long veranda wings. Photos viewed: distant front elevation, construction, porte-cochere/veranda. North annex footprint 5dfaec48 (Omni Mount Washington Hotel, 1679m2) is separate GERS, not in this footprint.

## Match decision

confident: score137.8 point-in-footprint, polygon-overlap 0.96, name 'Omni Mount Washington Resort', 7721m2 Y-plan outline. Chosen GERS `586151a3-cf2b-4172-8662-93213e96fe5b` v1, score 137.8,
dist 0.0 m, area 7721.0 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.4391348, 44.2571267), never the NRHP point
(-71.43950164269552, 44.2576862672657).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/domes/turrets, porch/steps as documented.

5. Fix round stage-5 (judge 2.40, NW arm flat prism / towers swallowed): NW and north arms of the Y and the long west facade rebuilt as diagonal wings traced from the footprint polygon — walls, four floors of regular windows on both long faces, veranda roof/deck/columns on the front face, pitched hip roofs with cornice strips. Both octagonal towers restored proud of the south facade at the footprint's semicircular bumps, five stories (20.5 m) with cornice and conical caps to 26.5 m and windows on three faces per floor. Porte-cochere remodelled as an open canopy on columns; south/east verandas gained decks. Regression check: window bays regular per wing/floor, silhouette now Y-plan with two tower cones. Total height updated to 26.5 m (tower caps).


6. Fix round stage-6 (re-judge 3.00, towers small cones swallowed by south block / merged junction roof): both octagonal towers enlarged r 7.5→8.8 m, moved south (centre v −53→−56, face ~6.8 m proud of the south facade, through the veranda) and raised (shaft 20.5→23.0 m, cone apex 26.5→29.0 m), with trim story rings at each floor and larger sash on south/SW/SE faces at five levels. Central Y-junction roof broken into two hip masses at different ridge heights (21.5 / 20.3 m) split by a transverse valley band with junction cornice. Regression check: tower/window bay rhythm regular; total height updated to 29.0 m (tower caps).
Heights eave 17.0 m / total 29.0 m (raised tower caps, stage-6) from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 78000213 Mount Washington Hotel
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: NW arm of the Y is a flat-capped prism with no walls, windows, veranda or pitched roof; rebuild it as a wing and restore both octagonal towers.
footprintProblem: complex

Identity/footprint are confident (named, 7721m2 Y-plan), but the model does not fill it as a building: the NW arm is a solid flat prism.
South bar/central spine/east wing are rectangular hip blocks; the two five-story octagonal towers are swallowed by the blocks and barely read in render.
Four floors of regular windows appear only on a few faces; long verandas, porch-around and porte-cochere are token slabs/posts.
White clapboard/dark hip palette is right, but silhouette vs the nomination photos is not yet the Spanish-Renaissance hotel.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Octagonal towers still read as small cones swallowed by the south block and central Y-junction roof is one merged hip mass; make towers proud/full-height and break up junction roof.
footprintProblem: complex
NW/north arms are now real diagonal wings with walls, four floors of regular windows, verandas and pitched roofs instead of a flat prism — the largest stage-3 defect is fixed with no bay-rhythm regression.
South/east blocks and verandas remain slab/token and tower walls merge into the facade in render, so Spanish-Renaissance silhouette is still weak.
Improvement vs prior mean 2.40 (+0.60), still below pass bar.

## Re-judge after stage 6
Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Wing/junction roofs still overlap as merged hip planes and verandas are token slabs; towers (r8.8m, face 6.8m proud through veranda) now overshoot the footprint bumps — rebuild roof planes/veranda depth and trim towers to the bumps.
footprintProblem: complex
Towers now read full-height five-story octagons with story rings, cornice and sash on three faces, and the junction roof is split into two hip masses; candidate.gltf verified identical to rounds/stage-6.gltf (bounds height 29.0m).
No regression vs stage 3: NW/north diagonal wings and regular four-floor bay rhythm retained; the invented valley band is minor, but tower enlargement is evidence-based in kind yet oversized in degree.
Improvement vs stage-5 mean 3.00 (+0.20), still below pass bar.
