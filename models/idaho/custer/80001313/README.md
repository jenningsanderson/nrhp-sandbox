---
nrhp_ref: '80001313'
name: McKendrick House
state: idaho
county: custer
city: Challis
address: 4th St.
gers_id: 61c739ae-c81c-4371-b8fd-17f29ae95659
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.234948
lat: 44.503445
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001313
sculpt: sculpt.py
anchor:
  lon: -114.234948
  lat: 44.503445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a0629780a8f5cc05c3d27bd6f404640d21a834e088f5cc05c3d27bd6f404640d21a834e088f5cc055185b08724046408a0629780a8f5cc055185b08724046408a0629780a8f5cc05c3d27bd6f404640
  bbox:
  - -114.235014
  - 44.50341
  - -114.234882
  - 44.50348
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001313 — McKendrick House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 4/3/3/4/3 = 3.40 HELD (JUDGE.md); stage-6 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

White frame/clapboard house, symmetrical facade centered panel door flanked by two-over-two sash, hip-roofed porch on thin square posts with thicker bases, scrolled bargeboards, flush corner posts/aperture frames, thin molded window heads. Photo from southwest: porch front, gable side right.

## Match decision

Chosen 61c739ae v4 score38.0 dist2.0m area81m2 10.5x7.7m, margin over distant named blocks. Assumptive/score criteria met, 4th St.
Anchor = footprint ring vertex-mean (-114.234948, 44.503445), never the NRHP point (-114.23503262299994, 44.50339803400004).
Overture 2026-12-16.0, GERS 61c739ae-c81c-4371-b8fd-17f29ae95659 v4, score 38.0, dist 2.0m, area 81.1m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 10.2x7.4m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.2m / total 5.4m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.3, 0.28, 0.26, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Roof form from photo (gable, ridge E-W); porch depth estimated. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Roof pitch lowered (total 4.9 m), porch posts reduced to four thin square posts with thicker bases at wide spacing, symmetrical door/two-over-two facade exposed, scrolled bargeboards suggested by gable pediment trim.
footprintProblem: none.

## Stage-6 fix (stage-5 final judge block applied)

Stage-5 final score 3.40 HELD (JUDGE.md). Porch roof made shallow/low and narrower so centred door and enlarged two-over-two facade read beneath it; window heads/sills, layered bargeboard pediments, dark foundation band.
footprintProblem: none.

## Judge reviews

# Judge review — 80001313 McKendrick House

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Roof is over-steep/large and porch posts too numerous and long; symmetrical centered door flanked by two-over-two sash is obscured under the porch roof.
footprintProblem: none

## Assessment
White frame house, gable side, hip-roofed front porch and foundation match southwest photo; scrolled bargeboards missing.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Lower roof pitch, thin square posts with thicker bases at correct spacing, expose symmetrical facade, add bargeboards.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Lowered roof and four porch posts help, but the symmetrical door/two-over-two facade remains obscured under the large porch/main roof slabs.
footprintProblem: none

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Four porch posts with bases and the symmetrical door/two-over-two facade read better than stage-5, but the large dark porch/main roof slabs still obscure the facade and scrolled bargeboards are token.
footprintProblem: none
