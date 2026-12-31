---
nrhp_ref: '80001301'
name: Building at 247 Pleasant Avenue
state: idaho
county: custer
city: Challis
address: 247 Pleasant Ave.
gers_id: 8f440167-82cb-4f90-94b2-5cc7bdbdd05e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.2367935
lat: 44.50341
eave_height_m: 3.2
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001301
sculpt: sculpt.py
anchor:
  lon: -114.2367935
  lat: 44.50341
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bde5eac7268f5cc02a1dacff73404640aa2c0abb288f5cc0e82d1ede73404640274eee77288f5cc08d5da27a6b4046403a07cf84268f5cc0cf4c309c6b404640bde5eac7268f5cc02a1dacff73404640
  bbox:
  - -114.236861
  - 44.50328
  - -114.236726
  - 44.50354
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001301 — Building at 247 Pleasant Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/3/4/2 = 3.00 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story hip-roofed classic cottage, three gabled/hipped extensions, pedimented front gable, white shiplap, mint-green trim (modelled trim), offset hip-roofed front porch, panel door + one-over-one window, grey asphalt roof, brick chimney, matching gable garage to rear. Photo from north: front gable right, porch left.

## Match decision

Chosen 8f440167 v2 score24.9 dist15.1m area268m2 10.7x28.7m south of Pleasant Ave: long N-S footprint = house (north) + rear garage (south), both nominated, modelled as two masses. Rejected 11cacea7 north of street (wrong side/front) and smaller neighbours. Assumptive nearest-defensible <=25m, road Pleasant Ave.
Anchor = footprint ring vertex-mean (-114.2367935, 44.50341), never the NRHP point (-114.23690679399999, 44.50366848600004).
Overture 2026-12-16.0, GERS 8f440167-82cb-4f90-94b2-5cc7bdbdd05e v2, score 24.9, dist 15.1m, area 267.9m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 10.4x11.5m at offset (0,8.2) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.2m / total 5.2m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.38, 0.36, 0.34, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: House/garage split within merged footprint estimated from photo; mint trim approximated by pale trim material. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

House/garage gap tightened (garage moved north, ~4.5 m gap), front gable extension enlarged with pediment, offset porch widened, east extension break added, hip roof lowered. Identity/split still estimated within merged footprint.
footprintProblem: unsure-match.

## Judge reviews

# Judge review — 80001301 Building at 247 Pleasant Avenue

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: House and rear garage are separated by an exaggerated gap in the long merged footprint, and the pedimented front gable/offset porch read far smaller than in the north photo under an oversized hip roof.
footprintProblem: unsure-match

## Assessment
White shiplap, grey roof, chimney, porch and two nominated masses are present; front door/window rhythm and three extensions are only weakly legible.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Tighten house/garage split to photo proportions, enlarge front gable and porch, add extension breaks; verify match/split before raising footprint.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Pedimented front gable and offset porch still read small under the oversized hip roof, and the house/garage split in the merged footprint remains estimated.
footprintProblem: unsure-match
