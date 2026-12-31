---
nrhp_ref: '13000293'
name: Bohman, Ole, House
state: idaho
county: latah
city: Troy
address: 114 N. Main St.
gers_id: da1600bb-dae6-4981-bb42-6615542373a5
overture_version: 4
status: held
held_reason: awaiting independent judge
lon: -116.77257224
lat: 46.740853449999996
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000293
  shpo_form: https://history.idaho.gov/wp-content/uploads/2018/09/Bohman_Ole_House_13000293.pdf
sculpt: sculpt.py
anchor:
  lon: -116.77257224
  lat: 46.740853449999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ea6404af71315dc0d4282499d55e4740a85bd14172315dc05116bebed65e4740a0d4a8d175315dc0e180f167d35e47404d21a17774315dc0a75a0bb3d05e474067f915c671315dc0e757ce39d35e47406125d52d71315dc047f07508d25e4740e523ce2f6f315dc0404173e7d35e47408b4bfa2070315dc02250a2cad55e47405b689da770315dc0574ff74bd55e47404fd1ec1571315dc03f219628d65e4740ea6404af71315dc0d4282499d55e4740
  bbox:
  - -116.7728161
  - 46.740744
  - -116.7724113
  - 46.7409285
publishable: true
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 13000293 — Bohman, Ole, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1913 one-and-one-half-story house 28x45ft, front-gabled standing-seam metal roof, gray with white trim, wide clapboard first story to sill line, narrower above, shingled second story/gable, full-width inset closed-rail porch on tapered square posts, entry + cottage window flanked by narrow leaded sash, three grouped gable windows, east boxed bay under gabled dormer, NE breakfast-nook addition, rear enclosed hipped porch, west shed dormer pair, chimney SE. Photos 1-4 (SHPO form).

## Match decision

Shares merged 307m2 GERS with Axel Bohman House 116 N Main (duplicate GERS grouped); Ole modelled in SE half by address order, documented 8.5x13.7m plan inset. Chosen da1600bb-dae6-4981-bb42-6615542373a5 v4, score 10.6, dist 29.4 m,
area 307.0 m2. Anchor = footprint ring vertex-mean (-116.77257224, 46.740853449999996),
never the NRHP point (-116.77239088999994, 46.740537810000035).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 3.6 m / total 7.6 m from nomination form, documented
dimensions and photo proportion. Wall [0.52, 0.54, 0.52, 1], roof [0.62, 0.64, 0.66, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.
