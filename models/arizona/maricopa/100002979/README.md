---
nrhp_ref: '100002979'
name: Our Lady of Perpetual Help Mission Church
state: arizona
county: maricopa
city: Scottsdale
address: 3817 N Brown Ave.
gers_id: f58a7d56-7490-4601-bdfc-40bc330699e4
overture_version: 3
status: finished
held_reason: null
lon: -111.9242812
lat: 33.49200874
eave_height_m: 5.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002979
sculpt: sculpt.py
anchor:
  lon: -111.9242812
  lat: 33.49200874
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001c67898425fb5bc008cfdfdffbbe4040da26704628fb5bc0448b6ce7fbbe4040a486db4628fb5bc00817974ffbbe4040099167f228fb5bc0c7551b52fbbe40409e503ef328fb5bc09833db15fabe40405029c0c128fb5bc003740415fabe40401b892bc228fb5bc09edca5c3f9be4040e5e896c228fb5bc045f30016f9be40407aa86dc328fb5bc03ad5b551f8be4040d9c7afc428fb5bc04ca20337f7be4040539a289d23fb5bc06ae9c028f7be4040a07c8b9823fb5bc08b51d7dafbbe40401c67898425fb5bc008cfdfdffbbe4040
  bbox:
  - -111.9243744
  - 33.4919177
  - -111.9240476
  - 33.4920625
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002979 — Our Lady of Perpetual Help Mission Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

1933 OLPH Mission Church, single-story rectangular, Mission Revival curvilinear parapet west facade, three-story bell tower NW corner dome+cross, four-bay north arcade, lath/stucco, stained glass. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `f58a7d56-7490-4601-bdfc-40bc330699e4` v3, score 104.2, dist 0.0 m,
area 462 m², Overture height 6.261362075805664, name Old Adobe Mission Catholic Church.
Point-in-footprint / score>=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-111.92428120, 33.49200874), never the NRHP point [-111.92422199999999, 33.49200600000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.9×30.3 m frame at 89.6°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.9, 0.82, 0.68, 1] texture stucco; roof [0.45, 0.36, 0.3, 1]. Eave 5.2 m / total 6.4 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: low shingle roof behind visible stepped curvilinear west parapet, NW bell tower with seated dome/cross, four-bay north arcade attached to north wall, tall stained-glass arch openings. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100002979 Our Lady of Perpetual Help Mission Church

Scores: 2/2/3/3/4 = 2.80
Verdict: HELD
Largest discrepancy: huge brown gable roof dominates and buries the curvilinear west parapet; four-bay north arcade is a slab at the wrong end
footprintProblem: none

Evidence/photo in Text p.4: single-storey rectangular Mission Revival, white lath/stucco, curvilinear parapet west facade, three-storey NW bell tower dome+cross, four-bay north arcade, stained glass, asphalt shingle roof largely hidden behind parapet. Renders: tower with cone dome and cross present (good), stepped parapet boxes barely read, but a steep brown gable roof is the dominant form, arcade is a flat slab on columns at the end wall, arch windows are small dark shards/bowties on all sides, door/window hierarchy weak. Cream stucco palette close to white; renderer ignores TEXTURE.

Regression/detail: candidate == stage-3. Confident point-in/name footprint. Bbox openings, arch-window shards, curved parapet not curved/readable, arcade misplaced, defining white parapet facade lost under roof.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/4/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: low shingle roof still dominates the nave and the curvilinear parapet reads stepped rather than curved
footprintProblem: none

Stepped curvilinear west parapet now stands in front of/above the low shingle roof, NW bell tower with seated dome and cross, four-bay north arcade attached to the north wall, tall blue stained-glass arch strip openings on modelled walls. Cream stucco palette close to white lath/stucco, texture ignored. Regression vs stage-3: buried parapet, misplaced arcade slab and arch shards fixed, no evidenced feature deleted; parapet stepping is panelization, scored as geometry in sculpt.py. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 met.
