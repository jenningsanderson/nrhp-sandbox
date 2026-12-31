---
nrhp_ref: '73000527'
name: Welsh Tract Baptist Church
state: delaware
county: new_castle
city: Newark
address: Welsh Tract Rd.
gers_id: 906d7ea5-587b-400f-bdb7-f129f91c9378
overture_version: 1
status: finished
lon: -75.7518406111111
lat: 39.65020596666667
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000527.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000527.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000527
anchor:
  lon: -75.7518406111111
  lat: 39.65020596666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e555e7621df052c0c358f0ec3cd343402be56b851ff052c058bca2a53cd343406d61cc4c1ff052c0d1feac9e38d3434044fcc3961ef052c019f329b638d34340b541dc8b1ef052c08a52e7f637d34340e5c814bd1df052c02545bf1138d34340dfc325c71df052c0cb27d0cc38d343405c72dc291df052c0bf1df2e038d34340e555e7621df052c0c358f0ec3cd34340
  bbox:
  - -75.7519239
  - 39.6501454
  - -75.75178
  - 39.6502968
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000527 — Welsh Tract Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'simple rectangular brick building with a wood-shingled jerkinhead roof'; 'iron date stone in the north facade, inscribed 1746'; 'brickwork is laid in Flemish bond, with segmental arches over the rectangular windows'; 'north (front) wall has been covered with smooth stucco'; 'belt course survives on the rear wall, to which has been added a frame shed'; 'wide box cornice'; 'rear wall and the sidewalls each have two windows with modern, six-over-six sash'; 'on the north the two present doors replace the original central entrance'. Photos viewed: stucco north gable front with two doors, brick side wall with two tall windows, jerkinhead (clipped gable) roof, rear frame shed, graveyard.

## Match decision

Top candidate chosen: exact name, score 52.4, dist 12.6 m (NRHP point just off the footprint). Identity confident. Footprint main rectangle plus small south shed projection matches text/photos; carriage sheds/caretaker house across road not modelled.

Chosen GERS 906d7ea5-587b-400f-bdb7-f129f91c9378 v1, score 52.4, dist 12.6 m,
area 165.5 m2, Overture height None, name 'Welsh Tract Baptist Church',
evidence ['dist 12.6m', "name-sim 1.00 'Welsh Tract Baptist Church'"]. NRHP point [-75.75167075899998, 39.650357764000034] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7518406111111, 39.65020596666667), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main u-4.0..9.7 v-4.9..6.3 (u north), jerkinhead approximated by hip roof inset 2.4, eave 4.4 ridge 7.4; two north doors, two windows each side/rear, box cornice, rear frame shed u-6.5..-4.0 v-1.6..2.6 with shed roof, small chimney.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   chimneys/dormers/porches as documented; lettering not modelled.
   Stage-3 saved from the final build, so stage-3 = candidate exactly.

Heights: eave 4.4 m, total 7.4 m. Eave 4.4 m, ridge 7.4 m from photo proportions (single tall story); no Overture height.

## Uncertainties

Unseen elevations follow the documented bay rhythm. Inferred block splits,
porch projections beyond the outline, and any tower/split positions noted in
the match decision are labelled inferences, not surveyed fact. Anchor
unverified. Held pending independent judge.

5. Stage-5 fix (judge HELD 3.20; largest discrepancy: jerkinhead modelled as
   full hip): replaced hip with a true clipped gable — side slopes to a short
   ridge, gable end walls rising to a 6.25 m clip line capped by small
   triangular hip planes. North front now smooth stucco (trim) including its
   gable trapezoid, against darker Flemish-bond brick sides/rear; 1746 date
   stone is a dark iron panel between the doors, not a window; chimney
   smaller and moved off the north end onto the ridge. Openings unchanged
   (two north doors, two windows per side/rear). Render checked vs photos:
   clipped-gable silhouette and stucco front read. `rounds/stage-5.gltf` =
   candidate (byte-identical).

## Judge reviews

# Judge review — 73000527 (Delaware New Castle tranche NJ7, wave 2)

Separate critical judge; did not sculpt this model. Evidence: README.md, sculpt.py,
cached nomination Text/Photos PDFs (cache-NC8), and candidate.gltf rendered with
pipeline/render_gltf_png.py into judge-scratch-NJ7/73000527-render.png.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.0/4.0/3.0/2.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Jerkinhead roof is modelled as a full hip, losing the clipped-gable silhouette and stucco north gable front.
footprintProblem: none

## Justification
Massing/roof 3.0: rectangular church and rear frame shed are right in plan, but roof_hip inset 2.4 makes a dominant full hip whereas photos/text show a jerkinhead: mostly gabled ends with clipped top corners. Openings/bays 4.0: two north doors, two windows on each side wall and rear pair flanking shed match Section 7 exactly, regular rhythm. Features 3.0: wide box cornice and watertable present; 1746 date stone is rendered as a window-like panel and the small chimney is oversized/placed at the north end. Materials/color 2.5: uniform pale brick everywhere — the smooth stucco north front vs Flemish-bond brick sides distinction is not modelled and brick is too pale. Footprint fit 3.5: exact name 12.6 m away, main rectangle plus south shed projection matches text/photos.

Identity confidence: high — exact Overture name 'Welsh Tract Baptist Church', footprint form (rectangle + shed) converges with nomination; NRHP point just off footprint.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.0/4.0/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Jerkinhead clip is oversized and roof still reads hip-like/dominant from some angles, with gable-trapezoid planes showing through the slopes in render.
footprintProblem: none
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); rendered to judge-scratch-NR5/73000527.png vs cache-NC8 photos. Stage-5 fix addressed prior largest discrepancy: full hip replaced by clipped gable with end gable walls and small hip cap planes, north front smooth stucco (trim) against darker brick sides/rear in code, 1746 date stone now a dark iron panel not a window, chimney smaller on ridge. Openings unchanged and exact (two north doors, two windows per side/rear, regular rhythm, no regression). Remaining roof proportion/clip size and pale render wash keep massing at 3.0, but pass bar met exactly. Footprint rectangle+shed matches text/photos. Identity: high, exact name 'Welsh Tract Baptist Church', dist 12.6 m.
