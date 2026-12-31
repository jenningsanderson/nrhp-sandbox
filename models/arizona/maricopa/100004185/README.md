---
nrhp_ref: '100004185'
name: O'Connor, Sandra Day, House
state: arizona
county: maricopa
city: Tempe
address: 1230 N. College Ave.
gers_id: 68f506f3-dc73-470e-8a57-8b24531ebe59
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.93327364
lat: 33.4418636
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004185.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004185.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004185
sculpt: sculpt.py
anchor:
  lon: -111.93327364
  lat: 33.4418636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000009be5b2d1b9fb5bc04bab21718fb840408d599b6bbdfb5bc02034716193b840407b8c4d86befb5bc0679eb70c93b8404010f0ff3ebefb5bc0dfc0e44691b84040947e6720bbfb5bc011f5ccdc8db84040d611d1f9bafb5bc0115729988cb840405fb35c36bafb5bc0beb4f2dc8cb840404241295ab9fb5bc0e2ec31ec8bb84040a207e34cb8fb5bc08f4afb308cb84040bfaac486b8fb5bc02260be068eb8404054afb6bdb8fb5bc0573f36c98fb840409be5b2d1b9fb5bc04bab21718fb84040
  bbox:
  - -111.9335037
  - 33.4417701
  - -111.9331238
  - 33.4419977
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004185 — O'Connor, Sandra Day, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

1958 Sandra Day O'Connor House, single-story adobe/wood/glass, exposed adobe walls, intersecting prow roofs, extensive glass walls. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `68f506f3-dc73-470e-8a57-8b24531ebe59` v1, score 90.0, dist 0.0 m,
area 349 m², Overture height 4.3, name None.
relocated 2009 to Papago Park site; footprint is current site
Anchor = footprint ring vertex-mean (-111.93327364, 33.44186360), never the NRHP point [-111.93321999999995, 33.44183000000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.1×41.7 m frame at 65.4°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.72, 0.52, 0.36, 1] texture stucco; roof [0.45, 0.33, 0.24, 1]. Eave 3.4 m / total 5.0 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: intersecting prow ranges (tapered prow ends, prow roof planes) inside footprint, floor-to-ceiling glass walls, adobe course strips on solid ends, chimney. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100004185 Sandra Day O'Connor House

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: two long crossing gable ranges replace intersecting prow roofs and extensive glass walls; bbox ranges far exceed the 349m2 footprint
footprintProblem: too-big

Evidence: 1958 single-storey adobe/wood/glass, exposed adobe walls, intersecting prow roofs, extensive glass walls, relocated 2009 to Papago Park (footprint is current site). Renders: elongated brown gable masses with pale shards, low pale walls, tiny bowtie windows, thin columns floating at bbox edge on opposite view. No prow geometry, no glass-wall transparency, no adobe coursing (stucco TEXTURE ignored, adobe palette in README only).

Regression/detail: candidate == stage-3. Bbox openings/bowties, roof shards, floating columns, footprintProblem too-big, defining prow/glass/adobe absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: prow roof planes are exaggerated/spiky and the extensive glass walls read sparse in render
footprintProblem: none

Intersecting prow ranges with tapered prow ends inside the footprint replace crossing gable shards; floor-to-ceiling glass strip panels in sculpt.py on modelled faces, adobe course strips on solid ends, chimney. Glass is extensive in code but painter sorting/wall planes hide much of it, and prow planes overshoot as sharp fins. Adobe/glass palette plausible, texture ignored. Regression vs stage-3: bbox ranges, bowties and floating columns fixed; prow exaggeration remains. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
