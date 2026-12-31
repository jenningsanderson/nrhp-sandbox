---
nrhp_ref: '80001312'
name: I.O.O.F. Hall
state: idaho
county: custer
city: Challis
address: Main Ave.
gers_id: 396a640f-7479-4071-8cc9-753779bdeb18
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23399726666666
lat: 44.504778933333334
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001312
sculpt: sculpt.py
anchor:
  lon: -114.23399726666666
  lat: 44.504778933333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f783cb74f98e5cc0946cd0f29740464092a4b5b3f98e5cc0c2548e249c404640fe8ef2ddf78e5cc0a43be3569c4046403aa7a32df88e5cc0d1ef56f1a1404640e4b0451cfc8e5cc06c2ae67ba14046400e78aa8dfb8e5cc0e20918b897404640f783cb74f98e5cc0946cd0f297404640
  bbox:
  - -114.2341376
  - 44.5046301
  - -114.2338786
  - 44.5049421
publishable: false
footprint_problem: too-big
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

# 80001312 — I.O.O.F. Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 3/3/2/3/2 = 2.60 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story I.O.O.F. Hall built in sections: twin identical gabled sections, roof later extended to one truncated gable, original gables apparent on facade as raised decoration with Queen Anne woodwork fans over IOOF letters (lettering not modelled), upper one-over-one sash with molded heads, lower 1970s board-and-batten + single-pane windows, covered rear stair, rubble foundation. Photo from northwest: twin-gable front, dark lower storey, long white side.

## Match decision

Chosen 396a640f v1 score34.7 dist5.3m area506m2 merged L bbox20.6x34.5m. Modelled main hall 14x26m in west/north part of footprint; east/south merged extent demoted, not overscaled. Rejected 95865f92 east neighbour.
Anchor = footprint ring vertex-mean (-114.23399726666666, 44.504778933333334), never the NRHP point (-114.23391332099999, 44.50472130700007).
Overture 2026-12-16.0, GERS 396a640f-7479-4071-8cc9-753779bdeb18 v1, score 34.7, dist 5.3m, area 505.5m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 14.0x26.0m at offset (-3.5,3.0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 6.4m / total 9.2m from nomination form and photo proportion.
Wall [0.92, 0.9, 0.84, 1] (baseColorFactor set), roof [0.3, 0.28, 0.26, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: Merged footprint extent uncertain; twin-gable front north inferred from photo view. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Hall inset to 11x18 m within merged L footprint; twin raised decorative gables rebuilt as protruding pediments with inner panel + plain fan battens (no lettering), dark board-and-batten lower storey as solid front mass, upper sash row aligned under gables.
footprintProblem: too-big.

## Judge reviews

# Judge review — 80001312 I.O.O.F. Hall

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Twin raised gables with Queen Anne fans that define the facade are absent — front is nearly flat — and dark board-and-batten lower storey is modelled white; footprint is a 506 m2 merged L.
footprintProblem: too-big

## Assessment
Long two-storey white hall, truncated gable roof and upper sash row present; lower single-pane rhythm weak.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Add twin decorative gables/fans, dark lower board-and-batten, verify hall extent within merged footprint.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Twin gables and dark lower storey are now present but the gables are token-sized against the photo facade; hall inset in merged L footprint is estimated.
footprintProblem: too-big
