---
nrhp_ref: 85001198
name: United Baptist Church of Lakeport
state: new-hampshire
county: belknap
city: Laconia
address: 23 Park St.
gers_id: fb0dda83-920f-41d0-9c0a-276f9f5671d7
overture_version: 2
status: finished
held_reason: null
lon: -71.462910072
lat: 43.548986533
eave_height_m: 8.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001198
sculpt: sculpt.py
anchor:
  lon: -71.462910072
  lat: 43.548986533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000c750a96d9edd51c0af5120fd40c6454027a435069ddd51c007770c3444c645400971e5ec9ddd51c0890d710745c64540b51666a19ddd51c04d373fb445c64540de8c3ff69fdd51c0f3e505d847c6454067875341a0dd51c02fbc372b47c645405402bdcba0dd51c08e7cb9aa47c64540efc682c2a0dd51c00b56e6f747c6454084b46be7a0dd51c0e1325d3e48c645407ef49727a1dd51c02e2cc94b48c64540e35de454a1dd51c0cfc76b1448c64540e26eb5f3a2dd51c0ada1d45e44c64540b304be47a2dd51c060f01fc143c645407803160aa2dd51c0a269e44e44c645400d22ad8ca1dd51c0662321db43c64540a759a0dda1dd51c0eabfbd2143c645408b1bb7989fdd51c026ca390c41c64540f0e3c3479fdd51c0a32d9dc541c64540c750a96d9edd51c0af5120fd40c64540
  bbox:
  - -71.4630708
  - 43.5488583
  - -71.462709
  - 43.5490813
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: ebad1fea-9c32-445c-a9c0-86fed5a1c00c
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001198 — United Baptist Church of Lakeport

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

Victorian wooden church facing NW to Park St, 2.5 stories, cruciform plan with wide transepts, intersecting steep slate gables, brick lower story, clapboard+decorative shingle main level, large semicircular memorial windows (4 rectangular + rose) in front and both transept gables, semicircular stained-glass side windows, round NE stair tower with conical slate roof, square 5-stage SW entry-belfry tower (buttresses, paired arched windows, open belfry, clock stage, octagonal slate spire with pinnacles), 2 brick chimneys on NE roof slopes. Photo 1 (NW front) viewed.

## Match decision

CONFIDENT: score115.0, point-in-footprint, name-sim 1.00 'United Baptist Church of Lakeport', 405.6m2 cruciform outline.
Chosen GERS `fb0dda83-920f-41d0-9c0a-276f9f5671d7` v2, score 115.0, dist 0.0 m, area 405.6 m².
Anchor = footprint ring vertex-mean (-71.462910072, 43.548986533), never the NRHP point (-71.46291574599996, 43.54893339200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 55°, front at +v).
2. Openings/features: doors/windows/bays per Section 7 and photo 1.
3. Refinement: bands/cornices, chimneys, columns/porch/steps, clocks/spires as documented; lettering not modelled.

Heights eave 8.5 m / total 24.0 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85001198 United Baptist Church of Lakeport
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/3/5 = 4.00
Verdict: PASS
Largest discrepancy: Use brick lower story and decorative shingle/stained glass instead of light accent bands; add remaining pinnacles.
footprintProblem: none
Cruciform steep-gable church, round NE stair tower and square SW belfry tower match named point-in-footprint outline.
Large memorial/rose arches in front and transepts plus paired tower arches follow photo.
Spire silhouette strong but pyramid-plus-cone stacking and only front pinnacles simplify clock/belfry stages.
Identity and footprint excellent; materials are the limiting category.
