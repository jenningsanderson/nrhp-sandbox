---
nrhp_ref: '15000988'
name: Durant Illinois Central Railroad Depot
state: mississippi
county: holmes
city: Durant
address: 436 E. Mulberry St.
gers_id: ce7c7118-86fa-4a80-874e-7060f2373a10
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.8532154
lat: 33.0737108
eave_height_m: 4.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000988
sculpt: sculpt.py
anchor:
  lon: -89.8532154
  lat: 33.0737108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f4609c09977656c07aa702ee79894040c97cf612997656c06864eb747b894040d257eb1f9f7656c032b500c864894040fd3b91169d7656c044f8174163894040f4609c09977656c07aa702ee79894040
  bbox:
  - -89.8534622
  - 33.0733415
  - -89.8529686
  - 33.0740801
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000988 — Durant Illinois Central Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two one-story rectangular brick buildings joined by a gable-roof breezeway: north public/office building with Spanish barrel-tile roof, shaped parapet with cast-stone cap, projecting bays, Craftsman multi-light-over-single windows, cast-stone watertable, brick chimney; south warehouse/express building with hipped tile roof, broad eaves, nine-light windows paired between sliding freight doors.

## Match decision

Chosen GERS `ce7c7118-86fa-4a80-874e-7060f2373a10` v4, score 90.0, dist 0.0 m,
area 1069.0 m², sources Microsoft ML Buildings. Score 90 point-in-footprint, 1069m2, 84.6x12.7m NNW-SSE merged footprint covering both buildings and breezeway; modelled as two masses with breezeway gap inside it.
Anchor = footprint ring vertex-mean (-89.8532154, 33.0737108), never the NRHP point
(-89.85321419899998, 33.07374482600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 84.6×12.7 m frame (u at 70°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.4 m / total 6.8 m from nomination/photo
proportion. Held/identity flags: merged footprint (two buildings+breezeway in one GERS). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

North building given a Spanish barrel-tile roof profile (arc of strips), shaped parapets with cast-stone caps at both ends and along both fronts, Craftsman multi-light windows with transom lights and a windowed projecting bay; breezeway opened with arched fronts, molded cornices and thicker posts so the two buildings no longer read as one bar. Regression/detail: freight-door rhythm retained. Merged footprint still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Durant Illinois Central Railroad Depot (15000988)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 2
- Materials/colour: 4
- Footprint fit: 3

Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
footprintProblem: merged

Largest discrepancy: Two depot buildings read as one 80 m bar; Spanish barrel-tile roof and shaped parapet are reduced to a gable and one end block, breezeway is roof-only.

## Evidence comparison

One-story brick north office + south warehouse joined by gable breezeway, tile roofs, projecting bays, freight doors; model has two blocks, breezeway roof, freight doors, watertable and brick/tile palette inside one merged footprint.

## Specific fix instructions

1. Give north building barrel-tile profile and shaped parapet with cast-stone cap along its front.
2. Open breezeway with posts/arches; add Craftsman multi-light windows and projecting bay detail.

## Regression / detail pass

Freight-door rhythm regular; merged footprint limits plan fidelity.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Spanish barrel-tile profile, shaped parapets with cast-stone caps, Craftsman multi-light windows, projecting bay and opened arched breezeway are real improvements; freight-door rhythm regular, brick/tile palette right. Separation of north office and south warehouse remains weak in silhouette.

Scores (footprint/massing/openings/materials/detail): 3/3/3/4/4. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: The two depot buildings still read largely as one long bar inside the merged footprint.
footprintProblem: merged
