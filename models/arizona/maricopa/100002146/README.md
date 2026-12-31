---
nrhp_ref: '100002146'
name: Ponderosa II
state: arizona
county: maricopa
city: Mesa
address: 602 S. Edgewater Dr.
gers_id: ee0add91-5d66-400f-ab9c-050955e09a6a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.68292769
lat: 33.40371285
eave_height_m: 3.2
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002146
sculpt: sculpt.py
anchor:
  lon: -111.68292769
  lat: 33.40371285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001fb935e9b6eb5bc0944a7842afb34040c09657aeb7eb5bc0085a8121abb3404085b2f0f5b5eb5bc00e4b033faab340409160aa99b5eb5bc043588d25acb34040a9bc1de1b4eb5bc07e8ae3c0abb34040ebabab02b5eb5bc097e65608abb340403f3a75e5b3eb5bc0f0315871aab340402dcf83bbb3eb5bc0ea40d653abb34040daa84e07b2eb5bc0f0315871aab34040f9db9e20b1eb5bc035423f53afb340409df4bef1b5eb5bc01004c8d0b1b34040baf3c473b6eb5bc0e2e7bf07afb340401fb935e9b6eb5bc0944a7842afb34040
  bbox:
  - -111.683086
  - 33.403633
  - -111.682686
  - 33.403864
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002146 — Ponderosa II

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

1962-63 Ponderosa II ranch, one story wood frame, half-split log primary facade, board-and-batten rear, horizontal siding wings, cedar shake/stone granite materials, low-pitched roof. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `ee0add91-5d66-400f-ab9c-050955e09a6a` v2, score 90.0, dist 0.0 m,
area 609 m², Overture height 2.6034138202667236, name None.
Point-in-footprint / score>=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-111.68292769, 33.40371285), never the NRHP point [-111.68284999999997, 33.40373000000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×31.4 m frame at 72.9°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.48, 0.34, 0.22, 1] texture clapboard; roof [0.38, 0.3, 0.24, 1]. Eave 3.2 m / total 4.8 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: front-gable main/garage + rear range inside footprint, half-split log front courses, board-and-batten rear battens, decorative gable window/faux storey, wide porch attached on peeled-log posts. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100002146 Ponderosa II

Scores: 2/2/2/2/3 = 2.20
Verdict: HELD
Largest discrepancy: oversized crossing gable shards and pale walls replace half-split log front, board-and-batten rear and front-gable decorative window
footprintProblem: too-big

Evidence: 1962-63 one-storey ranch, half-split log primary facade, board-and-batten rear, horizontal siding wings, cedar shake/stone, front-facing main+garage gables, decorative gable window/faux second storey, wide covered porch peeled-log posts, shed porch roof. Renders: two huge dark gable planes with pale shards, low pale walls, tiny bowtie windows, porch slab on thin columns at bbox edge, one chimney. No log/batten/siding differentiation (clapboard TEXTURE ignored by renderer, walls pale despite brown palette), no gable window.

Regression/detail: candidate == stage-3. Bbox ranges too-big vs 609m2 footprint. Bowtie openings all sides, roof shards, porch offset, defining log facade/gable window/log posts absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: intersecting gable ranges still read as one dominant roof mass; log/batten differentiation is palette-strip only
footprintProblem: none

Front-gable main/garage + rear range inside footprint with valley plane, no shards; half-split log front courses, board-and-batten rear battens, decorative gable window/faux storey, wide porch attached on peeled-log posts, chimney. Openings regular strip panels incl. garage door. Brown log/shake palette reads, clapboard texture ignored. Regression vs stage-3: oversized shards, pale walls, bowties and offset porch fixed, no evidenced feature deleted. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
