---
nrhp_ref: '86002146'
name: Fisher, James M., House
state: idaho
county: washington
city: Weiser
address: 598 Pioneer Rd.
gers_id: e07c9c64-5e01-4b64-8753-bdaa2db8d920
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.97685747
lat: 44.25326373
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002146
sculpt: sculpt.py
anchor:
  lon: -116.97685747
  lat: 44.25326373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000068565b56863e5dc01bca9aa26d20464032b6c656863e5dc052bbbabe6a2046401ae725b5863e5dc052bbbabe6a204640e54691b5863e5dc000af2a56682046409fa39fba833e5dc06bef535568204640d44334ba833e5dc02351c3126a20464052370653833e5dc08e91ec116a20464087d79a52833e5dc01ca2c0f16b20464081b80611843e5dc01ca2c0f16b204640b6589b10843e5dc0860ac4a16d20464068565b56863e5dc01bca9aa26d204640
  bbox:
  - -116.976972
  - 44.253184
  - -116.9767653
  - 44.2533458
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002146 — Fisher, James M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Large two-story detached red-brick residence, basically rectangular, hipped roof with three lower cross gables (front south, east, west, off-center, partial eave returns), common-bond brick, sandstone lintels/sills, 1914 second story over rear kitchen, large symmetrical porch wrapping front and both sides with gable over front steps, Tuscan columns on brick pedestals, white sand-lime brick railing, one-over-one sash, leaded transoms, stained-glass window SW corner, cut shingles in gables. Modern garage west and metal shed rear noncontributing. Photo view from southwest.

## Match decision

REJECTED nearest candidate 0 (score 28.0, 12.0m, 91.7m2 7.3x12.6m): too small for one of largest private homes in Weiser with wraparound porch. Chosen candidate 1 score 21.7 dist 18.3m area 244.8m2, nearest defensible <=25m on Pioneer Rd, assumptive flagged. Candidate 2 south strip garage-scale. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.976857470, 44.253263730), never the NRHP point
(-116.97720052999995, 44.25326968300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 6.6 m / total 9.8 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.28, 0.21, 1], roof [0.32, 0.29, 0.26, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture brick.
Gaps: Porch wrap simplified front+sides within footprint; rear kitchen second story as rear block. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 2.90, footprint fit 2.5, footprintProblem unsure-match (merged recorded as too-big where applicable; cap stands, quality improved only). East/west shingled cross gables added, sandstone trim bands, stained-glass SW arch and leaded transoms, brick porch pedestals, gable over front steps, added side/rear openings. Match cap stands. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Three cross gables and wraparound porch read, but openings are sparse, rear/side walls blank and sandstone trim/leaded/stained glass absent; chosen footprint is an assumptive reassignment (score 21.7, nearest rejected as too small), capping fit.
footprintProblem: unsure-match

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Red brick, cross gables and wraparound porch now read, but sandstone trim and leaded/stained glass are weak and the footprint is an assumptive reassignment.
footprintProblem: unsure-match
