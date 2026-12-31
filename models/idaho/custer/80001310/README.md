---
nrhp_ref: '80001310'
name: False-Front Commercial Building
state: idaho
county: custer
city: Challis
address: Main Ave.
gers_id: 79bfe505-dc18-404a-a71e-60fb3f49dd5f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.23711499999999
lat: 44.5044685
eave_height_m: 3.4
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001310
sculpt: sculpt.py
anchor:
  lon: -114.23711499999999
  lat: 44.5044685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a2ed98ba2b8f5cc0de72f563934046406b44300e2e8f5cc0de72f563934046406b44300e2e8f5cc0d9e9077591404640a2ed98ba2b8f5cc0d9e9077591404640a2ed98ba2b8f5cc0de72f56393404640
  bbox:
  - -114.237186
  - 44.504439
  - -114.237044
  - 44.504498
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 80001310 — False-Front Commercial Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 4/3/3/4/2 = 3.20 HELD (JUDGE.md); stage-6 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

One-story commercial building, shiplapped false front with molded cornice, symmetrical facade: paneled transom door flanked by shiplapped-over windows, gable roof metal sheeting, rear lean-to with paneled door/single-light window, recent east door/window. Photo from northeast: tall pale false front, long gable side, cinder neighbour right.

## Match decision

Chosen 79bfe505 v4 score23.8 dist16.2m area74m2 11.3x6.5m: size/orientation fit narrow false-front store. Rejected 927b6406 384m2 merged block east and deda460c N-S long block (wrong orientation). Assumptive <=25m, Main Ave.
Anchor = footprint ring vertex-mean (-114.23711499999999, 44.5044685), never the NRHP point (-114.23686429399999, 44.50456771900008).
Overture 2026-12-16.0, GERS 79bfe505-dc18-404a-a71e-60fb3f49dd5f v4, score 23.8, dist 16.2m, area 73.5m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 11.0x6.2m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.4m / total 5.1m from nomination form and photo proportion.
Wall [0.86, 0.82, 0.74, 1] (baseColorFactor set), roof [0.45, 0.43, 0.4, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: False-front orientation east inferred from photo view; held for judge. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Symmetrical boarded facade made explicit (shiplapped-over windows with horizontal boards + heads, paneled transom door), cornice/corner posts strengthened; chimney removed (no chimney in nomination evidence). Orientation/match still inferred.
footprintProblem: unsure-match.
Identity: identity-held: false-front orientation/match inferred (score 23.8).

## Stage-6 fix (stage-5 final judge block applied)

Stage-5 final score 3.00 HELD (JUDGE.md). Identity-held, conservative: explicitly centred door with dark frame/transom/stile, mirrored boarded windows with dark outline, light field and thick horizontal boards, dark cornice/corner posts/band. Orientation/match still inferred.
footprintProblem: unsure-match.

## Judge reviews

# Judge review — 80001310 False-Front Commercial Building

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: False-front orientation/match are inferred (score 23.8); symmetrical paneled-transom door flanked by shiplapped-over windows is not clearly modelled on the front.
footprintProblem: unsure-match

## Assessment
Tall shiplap false front with cornice, long metal gable side and rear lean-to match northeast photo well.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Verify orientation/match; make symmetrical boarded facade explicit, check chimney evidence.

Final scores: 4/3/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Symmetrical boarded facade still does not read: door is offset and shiplapped-over windows are near-invisible, with match/orientation inferred.
footprintProblem: unsure-match

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Symmetrical centered transom door flanked by shiplapped-over windows now reads versus stage-5, but the gable peak shows above the flat false front and match/orientation remain inferred.
footprintProblem: unsure-match
