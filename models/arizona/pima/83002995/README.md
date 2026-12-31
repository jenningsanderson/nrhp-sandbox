---
nrhp_ref: '83002995'
name: U.S. Post Office and Courthouse
state: arizona
county: pima
city: Tucson
address: 55 E. Broadway
gers_id: 66fc174a-63d9-475e-8512-7f6e72447b3b
overture_version: 2
status: finished
held_reason: null
lon: -110.97010466
lat: 32.22134512
eave_height_m: 14.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002995
sculpt: sculpt.py
anchor:
  lon: -110.97010466
  lat: 32.22134512
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000008bd35ae212be5bc04e7743bf5b1c4040640d72721abe5bc05bb56b425a1c4040c3fea14f1abe5bc0441db171581c4040db711ea919be5bc01370bec74f1c40408873c3a519be5bc0ae06729a4f1c4040e9b81ad915be5bc0b924bd5e501c40404afe710c12be5bc0c5420823511c4040a934bd1f12be5bc0cab78839521c4040bb40eec712be5bc0cbf44bc45b1c40408bd35ae212be5bc04e7743bf5b1c4040
  bbox:
  - -110.9703642
  - 32.2211793
  - -110.9698516
  - 32.2215505
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002995 — U.S. Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1930 four-story brick Neoclassical U.S. Post Office/Courthouse, 141x115ft, flat roof with sloping mission-tile hip edge, south front with central glazed terra-cotta bay: six engaged columns in two stacked tiers, entries at either end of central bay, brick end bays with terra-cotta quoins, granite base, terra-cotta entablature, plain sides/rear.

## Match decision

score 90.0 point-in-footprint, area 1597.7m2, named James A Walsh US Courthouse; margin over 27.8m neighbour; documented 43x35m fits footprint bbox. Chosen GERS `66fc174a-63d9-475e-8512-7f6e72447b3b` v2, score 90.0, dist 0.0 m,
area 1597.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.97010466, 32.22134512), never the NRHP point (-110.96997765299994, 32.221398270000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43×35 m modelled block on footprint axes
   (u at 180°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/2.5/3/4/4.5): central terra-cotta bay rebuilt as a glazed dark-glass field with terra-cotta piers/spandrels and two tiers of six engaged columns in front; central windows moved onto the glazed-bay plane between columns, legible, no blank slab. Regression vs stage-3: end-bay/side/rear rhythm, hip roof and bands unchanged.

Palette wall [0.52, 0.3, 0.22, 1] / roof [0.55, 0.28, 0.16, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture brick.
Heights eave 14.5 m / total 16.0 m — Eave 14.5m/total 16.0m: four stories + tile hip edge, photo proportion; Overture height 15.2m consistent.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 83002995 U.S. Post Office and Courthouse

Scores: 3.5/2.5/3/4/4.5 = 3.50
Verdict: HELD
Largest discrepancy: central terra-cotta bay renders as a blank slab obscuring the glazed bay, its two tiers of six engaged columns and the windows between them
footprintProblem: none

## Critique
Four-story 43x35 m block, tile hip edge over a pale flat inset, granite/terra-cotta bands, quoins, end-bay and side/rear four-tier window rhythm and paired entries all match Section 7/photos; footprint is point-in, named, documented size. But the defining south central bay is a solid trim box (sculpt.py) with columns in the same trim material and front windows behind it, so the glazed, columned identity is illegible in both render views. Palette from sculpt.py (renderer ignores wall texture): brick red-brown, tile roof, dark glass — documented.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: window regularity good on sides/rear; bowtie shards in openings are painter-sort artifacts, scored from sculpt.py rectangular panels. No unevidenced chimney/dormer/signage (blank frieze only); hip roof intact, flat inset pale; porch/steps attached. Fix: recess/glaze central bay, contrast columns.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3/3.5/3/4.5 = 3.50
Verdict: PASS
Largest discrepancy: central bay is now a dark glass field, but Section 7/photo show light glazed terra-cotta with tall windows between columns; columns/windows merge into the dark field in render
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Stage-5 geometry verified in sculpt.py: two tiers of six engaged trim columns, piers/spandrels and five window bays between them replace the blank slab, so openings/features rise; but 'glazed terra-cotta' is ceramic glaze, not a dark glazed curtain, and the accent field inverts the light central bay in the photo. Four-story block, tile hip edge, end-bay/side/rear rhythm and paired entries unchanged and documented; palette otherwise brick/tile/dark glass from sculpt.py (renderer ignores wall texture). Footprint point-in, named, documented size.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3 blank slab, column/window geometry is a real improvement with no rhythm loss; bowtie shards are painter-sort, scored from sculpt.py rectangular panels. No unevidenced chimney/dormer/signage (blank frieze only). Detail defect retained: dark field should be light terra-cotta in any later round.
