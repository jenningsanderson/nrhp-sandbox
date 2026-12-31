---
nrhp_ref: '80001309'
name: Custer County Jail
state: idaho
county: custer
city: Challis
address: Main Ave.
gers_id: a3f42e90-67b7-448c-ac6a-b2d3bc1b640f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.230934225
lat: 44.50475265
eave_height_m: 3.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001309
sculpt: sculpt.py
anchor:
  lon: -114.230934225
  lat: 44.50475265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be62b25dc68e5cc069858ec29a404640e8f86871c68e5cc03fb8f1dd9c404640e101afe0c88e5cc057ccadb59c4046406a8995d1c88e5cc081994a9a9a404640be62b25dc68e5cc069858ec29a404640
  bbox:
  - -114.2310106
  - 44.5047181
  - -114.2308573
  - 44.5047872
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001309 — Custer County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-3 judge scores 4/3/3/4/2 = 3.20 HELD (JUDGE.md); stage-5 fix awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Custer County Jail: three coursed rock-faced rhyolitic stone walls, rear random rubble to courses, concrete cap stepping down sides hiding shallow tarred lean-to roof, deep-set modern windows/door, original barred side windows, heavy stone lintels. Photo from northwest: long low stone block, arched quonset neighbour left (not modelled).

## Match decision

Chosen a3f42e90 v1 score22.2 dist17.8m area84m2 12.2x7.6m behind/southwest of courthouse. Rejected a69b5e43 Custer County Courthouse and 90faf7ef school (wrong identity, duplicate claims) and sheriff/merged blocks. Assumptive <=25m, Main Ave rear of courthouse.
Anchor = footprint ring vertex-mean (-114.230934225, 44.50475265), never the NRHP point (-114.23118851699996, 44.50488030400004).
Overture 2026-12-16.0, GERS a3f42e90-67b7-448c-ac6a-b2d3bc1b640f v1, score 22.2, dist 17.8m, area 84.3m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted main block 12.0x7.4m at offset (0,0) in u-east/v-north frame, roof form per nomination/photos (see sculpt.py `massing`).
2. Openings/features: plain dark sash/shop/door openings, bay rhythm per Section 7/photos (`openings`); no X/star window triangulation, no invented grids, lettering not modelled.
3. Refinement: bands/cornices, porch/brackets/columns (s.cyl), chimneys, pediments/quoins as documented (`refinement`).

Heights eave 3.6m / total 4.1m from nomination form and photo proportion.
Wall [0.72, 0.64, 0.52, 1] (baseColorFactor set), roof [0.32, 0.3, 0.28, 1], accent dark sash [0.10, 0.14, 0.18, 1], texture stone.
Gaps: Photo length suggests longer than 12.2m footprint; modelled to footprint, held for judge. Mapillary not used — NPS text/photos were sufficient; SHPO not needed (digitized).

## Stage-5 fix (judge instructions applied)

Barred windows (vertical bars), stone coursing bands, stepping concrete cap on both long sides and lintels added. Photo length exceeds 12.2 m footprint; no longer footprint in match record, discrepancy documented, model not stretched beyond footprint.
footprintProblem: too-small.

## Judge reviews

# Judge review — 80001309 Custer County Jail

Independent judge (did not sculpt this model). Stage-3 candidate
(`rounds/stage-3.gltf`) rendered in 4 rotations (azimuth 45/135/225/315)
and compared against nomination Section 7 evidence and photo sheet in
cache-tranche2-10, plus README match/palette. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.
Footprint capped at 2 where footprintProblem is too-big or unsure-match.

Scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Photo building is longer than the 12.2 m footprint; modelled block is compressed, though form is otherwise close.
footprintProblem: too-small

## Assessment
Low coursed-stone block, stepping concrete cap hiding lean-to roof, deep-set openings and lintels match northwest photo; barred windows only implied.

## Regression / detail check
Stage-3 is the first judged candidate; no prior judged round to regress
against. Openings are generally regular where present, with no invented
X/star triangulation; silhouette details noted above are missing or
simplified rather than substituted with wrong ornaments.

## Fix instructions
Seek longer/correct footprint or document length discrepancy; add bars and stone coursing.

Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Barred windows, coursing and stepping cap now read, but the photo building is longer than the 12.2 m footprint so the block stays compressed.
footprintProblem: too-small
