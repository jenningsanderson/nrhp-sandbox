---
nrhp_ref: '87002480'
name: Kendrick Lookout Cabin
state: arizona
county: coconino
city: Pumpkin Center
address: Kaibab National Forest
gers_id: 0174a6be-4b42-49bc-8498-8adde811b98c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.84648262
lat: 35.40820155
eave_height_m: 2.4
total_height_m: 3.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002480.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002480.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002480
sculpt: sculpt.py
anchor:
  lon: -111.84648262
  lat: 35.40820155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003d81b0532cf65bc0740b5d8940b44140429a0c222df65bc04abac1ab40b44140cb4f05372df65bc0bc61365c3fb44140909614692cf65bc0e6b2d1393fb441403d81b0532cf65bc0740b5d8940b44140
  bbox:
  - -111.8465097
  - 35.4081795
  - -111.8464555
  - 35.4082236
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002480 — Kendrick Lookout Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix candidate awaiting independent re-judge (see JUDGE.md for stage-3 scores/verdict).

## Evidence (photos-only, text not digitized)

Text not digitized; Photos PDF viewed: small horizontal-log lookout cabin, gable corrugated-metal roof wide overhang, plank door in gable end with wood steps, 6-pane window in long side, metal stovepipe through roof slope, stone/log foundation.

## Match decision

Chosen GERS `0174a6be-4b42-49bc-8498-8adde811b98c` v1, score 16.3, dist 23.7 m,
area 19.9 m², sources OpenStreetMap, candidate name None.
Only candidate: 19.9 m2 (4.5x4.4 m) at 23.7 m, score 16.3; cabin size convergence, assumptive <=25 m, no road evidence.
Identity: identity_held: assumptive nearest cabin footprint.
Anchor = footprint ring vertex-mean (-111.84648262, 35.40820155), never the NRHP point
(-111.84675822699995, 35.408276270000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 174.20°,
   u -2.2..2.2 m, v -2.2..2.2 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.
5. Fix round (judge largest discrepancy): plank door moved to long side near one end beside 6-pane window with steps there, gable ends get small windows only, rectangular cabin inset in near-square footprint, stovepipe raised to 5.7 m with cap.
   Regression vs stage-3 render-checked; no irregular/overlapping openings added.

Palette wall [0.3, 0.22, 0.16, 1] / roof [0.62, 0.64, 0.65, 1] / accent [0.2, 0.16, 0.12, 1], texture clapboard —
from evidence materials, not generic tan. Heights eave 2.4 m / total
3.6 m. Eave 2.4/total 3.6 m from door/window proportion in photo.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 87002480 Kendrick Lookout Cabin

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: plank door placed in the gable end, whereas the photo shows it in the long side near one end beside the 6-pane window; identity assumptive (only candidate, 23.7 m, score 16.3)
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Photos-only (text not digitized): small horizontal-log cabin, wide-overhang corrugated-metal gable roof, long-side plank door with wood steps, 6-pane side window, tall metal stovepipe through the roof slope, stone/log foundation. Log-brown walls, pale metal roof, foundation band and steps are right in kind, but the near-square footprint makes it squatter than the rectangular photo cabin, door/window relationship is wrong, and the stovepipe is far too short.

Regression/detail: few openings, no invented dormers; stovepipe silhouette understated. Identity cap applied to footprint fit.

## Re-judge after stage-5 fix - 87002480

Separate critical re-judge (not the sculptor/fixer), tranche az6-2. Rendered candidate.gltf (byte-identical to rounds/stage-5.gltf) and rounds/stage-3.gltf, compared against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Identity caps applied honestly per README identity_held flags.

Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity remains assumptive: only candidate footprint, 23.7 m away (score 16.3), with no road/name evidence it is the Kendrick cabin
footprintProblem: wrong-building

Stage-5 moves the plank door to the long side near one end beside the 6-pane window with wood steps there, matching the photo; gable ends now carry only small windows. The cabin is inset as a rectangle within the near-square footprint, horizontal-log brown walls, wide-overhang pale corrugated-metal gable roof, foundation band, and stovepipe raised to 5.7 m with cap restore the photo silhouette vs the squat stage-3 form with short pipe.

Regression/detail: few openings, regular and uninvented vs stage-3; stovepipe silhouette now correct in scale, no dormers/signage added. Mean reaches the bar but footprint fit is capped below 3 on identity, so HELD.
