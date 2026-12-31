---
nrhp_ref: '10000156'
name: Vradenburg, George H., House
state: arizona
county: maricopa
city: Phoenix
address: 1600 W. Colter St.
gers_id: 31d348ac-3fb4-4782-9d09-265f58ad15eb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0938038
lat: 33.5135474
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000156
sculpt: sculpt.py
anchor:
  lon: -112.0938038
  lat: 33.5135474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac5791d101065cc024287e8cb9c1404083f8c08eff055cc0b3b45373b9c14040fa42c879ff055cc074b2d47abfc1404023a298bc01065cc0e525ff93bfc14040ac5791d101065cc024287e8cb9c14040
  bbox:
  - -112.093861
  - 33.513472
  - -112.093718
  - 33.513659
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

# 10000156 — Vradenburg, George H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Single-story c.1929 Tudor Revival farmhouse, irregular rectangular plan, cross-gable roof overhanging eaves, stucco-covered brick, wood shingle roof, 1,600+ sq ft, fronts south on Colter. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `31d348ac-3fb4-4782-9d09-265f58ad15eb` v1, score 31.0, dist 9.0 m,
area 261 m², Overture height 5.8, name None.
identity_held assumptive nearest 9m matching Colter St; larger 536m2 neighbour rejected as barn/long outbuilding mass
Anchor = footprint ring vertex-mean (-112.09380380, 33.51354740), never the NRHP point [-112.09367533399995, 33.51340063200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.4×12.8 m frame at 88.7°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.86, 0.78, 0.64, 1] texture stucco; roof [0.42, 0.34, 0.26, 1]. Eave 3.4 m / total 5.6 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: cross-gable ranges with valley planes, basket-handle porch arcade (thick columns, arch spandrel, solid balustrade, flared shed) attached, gable chimney + vents, eight-light casements (identity cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 10000156 Vradenburg House

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: assumptive identity caps footprint; cross-gable roof is crossing shards and the documented basket-handle porch arcade/chimney are absent
footprintProblem: none

Evidence: single-storey c.1929 Tudor Revival farmhouse, irregular plan, moderately pitched cross-gable, high front/wing gables, flared porch eave, partial-width porch with thick columns/basket-handle arches/solid balustrades, west-gable chimney, stucco brick, wood shingles, eight-light casements. Renders: two gable ranges intersect as large brown shards swallowing the walls, few bowtie windows, thin porch slab on two sticks at bbox edge, no chimney, no arcade. Stucco/shingle palette plausible; renderer ignores stucco TEXTURE.

Regression/detail: candidate == stage-3; script matches. Assumptive nearest-9m cap. Bbox openings, bowties, roof shards, unevidenced porch form, defining chimney/arcade/gable vents missing.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: assumptive identity (nearest 9 m) caps footprint; roof mass still dominates the single-storey walls
footprintProblem: none

Cross-gable ranges intersect with valley planes and no shards; basket-handle porch arcade with thick columns, arch spandrel, solid balustrade and flared shed is attached, gable chimney and vents present, eight-light casements are regular strip panels on modelled walls. Stucco/wood-shingle palette plausible, texture ignored. Regression vs stage-3: crossing shards, bowties, thin offset porch and missing chimney/arcade fixed; identity cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
