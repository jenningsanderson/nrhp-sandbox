---
nrhp_ref: '100004993'
name: Peoria Jail House
state: arizona
county: maricopa
city: Peoria
address: 8322 West Washington St.
gers_id: 46bcf61f-039a-48ad-a42c-dbe475b96a81
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.23874946
lat: 33.5808521
eave_height_m: 3.8
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004993
sculpt: sculpt.py
anchor:
  lon: -112.23874946
  lat: 33.5808521
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007094bc3a470f5cc02075e04158ca4040be761f36470f5cc02b172aff5aca40405ec76e55480f5cc0a89432045bca404011e50b5a480f5cc032b2bf4758ca40407094bc3a470f5cc02075e04158ca4040
  bbox:
  - -112.238791
  - 33.5808184
  - -112.2387214
  - 33.5809026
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

# 100004993 — Peoria Jail House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Peoria Jail House c.1939 WPA, rectilinear concrete clad stucco, flat roof National Folk, front/side walls extend past roof forming short parapets, small jail windows. NPS nomination not digitized; City of Peoria description used. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `46bcf61f-039a-48ad-a42c-dbe475b96a81` v2, score 25.0, dist 268.9 m,
area 59 m², Overture height 4.5, name Peoria Jail House.
identity_held reassignment: NRHP point in wrong buildings 269m away; exact-name Peoria Jail House footprint chosen by name/address convergence
Anchor = footprint ring vertex-mean (-112.23874946, 33.58085210), never the NRHP point [-112.23729526799997, 33.57870110600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.4×9.2 m frame at 179.4°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.86, 0.8, 0.68, 1] texture stucco; roof [0.62, 0.58, 0.52, 1]. Eave 3.8 m / total 4.3 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: flat roof inset behind short parapets, small barred jail windows, plain door/steps, unevidenced canopy removed (identity cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100004993 Peoria Jail House

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: reassigned exact-name identity caps footprint; small jail windows are huge bowties and an unevidenced entry canopy is added
footprintProblem: none

Evidence honestly substitute: NPS nomination not digitized (Text/Photos stubs), City of Peoria description used — c.1939 WPA rectilinear concrete/stucco, flat roof, front/side walls extend past roof as short parapets, small jail windows. Renders: flat parapet block broadly right, but pale trim roof slab, one enormous black bowtie window per wall, door shard with canopy slab at bbox edge, no small barred jail openings. Stucco palette plausible; renderer ignores TEXTURE, accent near-black dominates openings.

Regression/detail: candidate == stage-3. Reassignment (NRHP point 269m away in wrong buildings, exact-name footprint chosen) cap applied, substitute evidence labelled. Bbox openings/bowties, pale flat roof, unevidenced canopy.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: reassigned exact-name identity caps footprint; evidence is substitute (NPS not digitized)
footprintProblem: none

Flat roof inset behind short parapets, small barred jail windows as regular strip panels, plain door/steps, unevidenced canopy removed. Stucco palette plausible, texture ignored. Regression vs stage-3: huge bowtie windows, pale slab and canopy fixed, no evidenced feature deleted; identity/substitute-evidence cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
