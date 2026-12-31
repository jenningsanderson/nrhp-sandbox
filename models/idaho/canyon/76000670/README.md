---
nrhp_ref: '76000670'
name: Farmers and Merchants Bank
state: idaho
county: canyon
city: Nampa
address: 101 11th Ave., S.
gers_id: 574b820e-692d-42ba-a37e-2470747fea15
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.56151583333333
lat: 43.57949883333333
eave_height_m: 9.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000670.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000670.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000670
sculpt: sculpt.py
anchor:
  lon: -116.56151583333333
  lat: 43.57949883333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b35f77baf3235dc0d97c5c1b2aca45406878b306ef235dc053b131af23ca45409be61da7e8235dc0ad4d637b2dca4540c780ecf5ee235dc0ea04341136ca45407e1ea33cf3235dc053ce177b2fca45408429caa5f1235dc0cb660e492dca4540b35f77baf3235dc0d97c5c1b2aca4540
  bbox:
  - -116.561751
  - 43.579214
  - -116.561075
  - 43.579775
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000670 — Farmers and Merchants Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: medium-high (address point at merged block edge).

## Evidence (Section 7 read; Photos PDF viewed)

Two-story 60 by 90 foot sandstone Classical Revival bank, center two-story portico with two pair of Ionic columns supporting pediment, round-arched window over doorway in two-story frame, two first- and two second-story sash windows each side of portico in two-story frames, corner/between-window pilasters, balustrade above dentilled cornice. Photo shows symmetrical temple front with four columns and pediment.

## Match decision

Candidate is 45.8x42.5m merged block (1772m2) with point 0.4m from its edge; documented 27.4x18.3m bank inset toward NRHP point and flagged too-big; inset position approximate.
Candidate 574b820e-692d-42ba-a37e-2470747fea15 v1, score 39.6, dist 0.4m, area 1772.5m2, evidence ['dist 0.4m'].
Anchor = footprint ring vertex-mean (-116.56151583333333, 43.57949883333333), never the NRHP point [-116.561157934, 43.579574888000025].

## Model / stages / palette / heights

1. Massing: documented-form block 27.4x18.3m in footprint frame (u at 46.5°), offset (13,-7) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.81, 0.75, 0.63, 1], roof [0.45, 0.44, 0.42, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture ashlar; eave 9.6m / total 11.2m from nomination stories/dimensions and photo proportion.

Gaps: Pediment approximated with shallow gable over portico; sculpted pediment insignia not modelled; round arch simplified to tall sash. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3/3.5/3/3.5/2 = 3.0; Verdict: HELD; Largest discrepancy: Huge roof slab exposed above cornice instead of balustrade/parapet; round-arch window rectangular.; footprintProblem: too-big

Fix: Exposed roof slab inset behind parapet; balustrade rails added above dentilled cornice on all four sides; round-arch window rebuilt as tall segmental-arch sash. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Bank inset in merged block footprint (too-big cap); inset position approximate. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3/3.5/3/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: Huge roof slab exposed above cornice instead of balustrade/parapet; round-arch window rectangular.
footprintProblem: too-big

Final scores: 3/3.5/3.5/3.5/2 = 3.1
Verdict: HELD
Largest discrepancy: Bank inset in merged-block footprint; huge grey roof slab still exposed above balustrade and round-arch window remains rectangular.
footprintProblem: too-big
