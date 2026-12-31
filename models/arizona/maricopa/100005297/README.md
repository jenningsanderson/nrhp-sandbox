---
nrhp_ref: '100005297'
name: Avery, Frank and Emma, House
state: arizona
county: maricopa
city: Phoenix
address: 4203 North 44th St.
gers_id: c605c53b-63d6-48b8-9e74-ed45a69c1c87
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.986584
lat: 33.49696389
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005297
sculpt: sculpt.py
anchor:
  lon: -111.986584
  lat: 33.49696389
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000164b917c25ff5bc0ff5e0a0f9abf40400c1f115322ff5bc0edf318e599bf40406b274a4222ff5bc0e59a02999dbf4040b2b96a9e23ff5bc08692c9a99dbf4040cafb389a23ff5bc0855e7f129fbf40405e2ba1bb24ff5bc0265646239fbf4040176536c824ff5bc0da20938c9cbf40405e11fc6f25ff5bc0aa9cf6949cbf4040164b917c25ff5bc0ff5e0a0f9abf4040
  bbox:
  - -111.986663
  - 33.496884
  - -111.986466
  - 33.497044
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

# 100005297 — Avery, Frank and Emma, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Avery House 1920 Craftsman bungalow, one story, concrete walls sheathed brick/stucco (little pink bungalow), large brick fireplace/chimney, now Rafterhouse. NPS not digitized; Phoenix register/magazine descriptions used. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `c605c53b-63d6-48b8-9e74-ed45a69c1c87` v1, score 33.9, dist 6.1 m,
area 240 m², Overture height 6.3, name Rafterhouse.
identity_held reassignment: exact-name Rafterhouse (=Avery House) footprint chosen over nearer 294m2 mass; NPS not digitized
Anchor = footprint ring vertex-mean (-111.98658400, 33.49696389), never the NRHP point [-111.986404, 33.49688400000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9×17.3 m frame at 178.2°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.82, 0.66, 0.58, 1] texture stucco; roof [0.4, 0.33, 0.28, 1]. Eave 3.6 m / total 5.4 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: proportioned gable with wide eaves/brackets, full-width porch attached with brick piers on deck + columns, pink wall palette, large fireplace chimney, grouped casements (identity cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100005297 Avery House

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: reassigned Rafterhouse identity caps footprint; Craftsman bungalow is a huge gable slab with detached porch piers
footprintProblem: none

Evidence honestly substitute: NPS not digitized, Phoenix register/magazine — 1920 Craftsman bungalow one storey, concrete walls sheathed brick/stucco, little pink bungalow, large brick fireplace/chimney, now Rafterhouse. Renders: oversized dark gable roof dominating low pale walls, full-width porch slab on detached piers at bbox edge, small chimney box on opposite slope, bowtie windows. No Craftsman eave brackets/porch piers against wall, pink/brick palette only in README (renderer ignores stucco TEXTURE, walls pale).

Regression/detail: candidate == stage-3. Reassignment exact-name cap, substitute evidence labelled. Bbox openings/bowties, roof dominance/shards, porch offset, defining chimney/Craftsman detail weak.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: reassigned Rafterhouse identity caps footprint; pink Craftsman palette reads weakly and roof dominates
footprintProblem: none

Proportioned gable with wide eaves/brackets, full-width porch attached with brick piers on deck plus columns, large fireplace chimney, grouped casements as regular strip panels. Wall palette is pinkish in README/sculpt.py but renders beige-pink, stucco texture ignored. Regression vs stage-3: huge gable slab, detached piers and bowties fixed, no evidenced feature deleted; identity cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
