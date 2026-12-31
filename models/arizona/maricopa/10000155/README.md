---
nrhp_ref: '10000155'
name: Olney, George A/Everett E. Ellinwood House
state: arizona
county: maricopa
city: Phoenix
address: 6810 N. Central Ave
gers_id: 7dcdf904-e29c-4b42-90a6-797887e53f64
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07440097
lat: 33.53708328
eave_height_m: 6.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000155
sculpt: sculpt.py
anchor:
  lon: -112.07440097
  lat: 33.53708328
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000613e0fa4c1045cc0cebb56e7bdc44040917d9065c1045cc0cebb56e7bdc44040d33e0c63c1045cc07fcae7cbc1c440400e40b4a0c1045cc07fcae7cbc1c440407980dd9fc1045cc007c25fddc2c440405b649698c2045cc031410ddfc2c44040f0236d99c2045cc07392f7bbc1c44040e9ea330cc4045cc032d17bbec1c44040e9ea330cc4045cc0c6489b4fc2c440403c873254c5045cc085871f52c2c440406506e055c5045cc0a4ac3a06bfc440405a5bc2ebc4045cc00fed6305bfc44040189a46eec4045cc01d9320b7bac44040c0266bd4c3045cc0f41373b5bac44040f5c6ffd3c3045cc0d0ad2182bbc4404014fdeb26c2045cc07cafc67ebbc440407f3d1526c2045cc08de66d11bdc440402c9e7aa4c1045cc0f9269710bdc44040613e0fa4c1045cc0cebb56e7bdc44040
  bbox:
  - -112.0745444
  - 33.5369479
  - -112.0743034
  - 33.537197
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000155 — Olney, George A/Everett E. Ellinwood House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Two-story 1935 Mission Revival, irregular plan, low cross-hipped roof wide eaves, stucco-covered brick, rounded glazed ceramic tile roof, 4,800 sq ft main house. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `7dcdf904-e29c-4b42-90a6-797887e53f64` v2, score 21.4, dist 18.6 m,
area 468 m², Overture height 5.238986968994141, name None.
identity_held assumptive nearest <=25m matching Central Ave; guesthouse/garage contributors not modelled
Anchor = footprint ring vertex-mean (-112.07440097, 33.53708328), never the NRHP point [-112.07410333399997, 33.53710272400008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.6×22.3 m frame at 89.8°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.9, 0.83, 0.7, 1] texture stucco; roof [0.58, 0.28, 0.19, 1]. Eave 6.0 m / total 8.0 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: cross-hip main + lower wing/front hips abutting with valley plane, Mission arched entry porch attached with thick columns/arch spandrel, arched multi-light openings principal faces only (guesthouse contributor not in footprint; identity cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 10000155 Olney/Ellinwood House

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: assumptive identity (nearest 18.6m, score 21.4) caps footprint; cross-hipped roof reads as two crossing hip shards with uniform bowtie openings
footprintProblem: none

Evidence: two-storey 1935 Mission Revival, irregular plan, low cross-hipped tile roof, wide eaves, stucco brick, guesthouse contributor not modelled. Renders: main+secondary hip masses intersect with pale shards, eaves overshoot, windows small bowties on every bbox wall at both floors, entry porch is a thin tile slab on three thin columns at the bbox edge, not an evidenced Mission entry. Stucco/glazed-tile palette plausible; renderer ignores stucco TEXTURE, walls flat pale, accent is dark glass.

Regression/detail: candidate == stage-3 byte-identical; script matches candidate on inspection. Identity_held assumptive cap applied to footprint. Bbox openings, bowties, roof shards, floating porch columns, no guesthouse, no defining Mission detail (arched openings/tile coping) modelled.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: assumptive identity (nearest 18.6 m, score 21.4) caps footprint; guesthouse contributor not modelled
footprintProblem: none

Cross-hip main + lower wing/front hips abut with a valley plane, no hip shards; arched multi-light strip openings on principal faces and an attached Mission arched entry porch with thick columns/arch spandrel replace bowties and the floating slab. Hips read very low/flat in render and long walls are sparse. Stucco/glazed-tile palette plausible, texture ignored by renderer. Regression vs stage-3: bbox openings, shards and floating porch removed, no evidenced feature deleted; identity cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
