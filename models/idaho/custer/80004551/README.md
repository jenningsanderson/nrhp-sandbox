---
nrhp_ref: '80004551'
name: Buster Meat Market
state: idaho
county: custer
city: Challis
address: Main Ave.
gers_id: b7225752-cc81-402c-b145-ae9de9a5f644
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23719116666666
lat: 44.50535283333334
eave_height_m: 4.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004551
sculpt: sculpt.py
anchor:
  lon: -114.23719116666666
  lat: 44.50535283333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dc8310902f8f5cc0787fbc57ad404640191efb592c8f5cc02ae27492ad40464043cbba7f2c8f5cc082919735b14046405f96766a2e8f5cc07026a60bb1404640a75ce15d2e8f5cc041d653abaf404640653909a52f8f5cc0d0622992af404640dc8310902f8f5cc0787fbc57ad404640
  bbox:
  - -114.237283
  - 44.50529
  - -114.237082
  - 44.505408
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004551 — Buster Meat Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/2/3/4/2 = 2.80 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story stone Buster Meat Market, galvanized Mesker iron front dated 1897 with lion head/trefoils/garlands/egg-and-dart (ornament simplified, no lettering), rhyolitic foundation, coursed rusticated tuff front, random rhyolitic rubble sides, large tuff quoins, sheet-iron stamped rock-face wall, iron columns framing altered storefront doors, multi-pane windows over wood paneling, iron front off-white matching tuff. Photo from southeast: pedimented iron front, Board-and-Batten building right/east.

## Match decision

Chosen b7225752 v2 score35.0 dist5.0m area161m2 bbox16.0x13.0m. Modelled stone market 9x12m in footprint; irregular merged edges demoted. Rejected 1a407953 small fragment and 05f0d6df Teacup merged block (Board-and-Batten claim, overscaled). Assumptive/score, Main Ave.
Anchor = footprint ring vertex-mean (-114.23719116666666, 44.50535283333334), never the NRHP point (-114.23714655999999, 44.50524974900003).
Overture 2026-12-16.0, GERS b7225752-cc81-402c-b145-ae9de9a5f644 v2, score 35.0, dist 5.0m, area 161.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 9.0x12.0m at offset (-0.5,-0.5) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 4.4m / total 5.9m from nomination form and photo proportion.
Wall [0.8, 0.72, 0.58, 1] (baseColorFactor set), roof [0.45, 0.42, 0.38, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture ashlar.
Gaps: Iron-front ornament simplified to cornice/pediment/columns; footprint irregular. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Market inset to 7.6x10.5 m within merged footprint; Mesker iron front rebuilt: central pediment, stacked entablature/cornice with brackets, four iron columns, double doors, multi-pane storefront windows with transoms over paneled bulkheads, tuff quoins. Ornament/lettering not modelled.
footprintProblem: too-big.

## Judge reviews

# Judge review — 80004551 Buster Meat Market

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Mesker iron front is reduced to a weak frame: pediment, columns and multi-pane storefront over paneling are not legible, within an irregular merged 161 m2 footprint.
footprintProblem: too-big

## Assessment
Stone/tuff colour, one-storey block and iron-front plane present; quoins/rubble sides simplified.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Build pedimented iron front with columns/cornice, altered storefront doors and multi-pane windows; verify extent in merged footprint.

Final scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Mesker pediment, entablature, columns and multi-pane storefront now read, but doors are black against pale timber in the photo and inset scale is estimated.
footprintProblem: too-big
