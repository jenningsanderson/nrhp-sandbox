---
nrhp_ref: 85001325
name: Windswept Acres-Powers House
state: new-hampshire
county: sullivan
city: Goshen
address: NH 31
gers_id: 91f9b3d1-3aa5-434f-9708-d61d1ff02c48
overture_version: 2
status: finished
lon: -72.1201071
lat: 43.2586807
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001325
sculpt: sculpt.py
anchor:
  lon: -72.1201071
  lat: 43.2586807
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac472b08af0752c0d5809c8b1aa14540be28e6c5ae0752c0a97fb50f1ea145408efa35a3b00752c0d35a87591ea14540b1b90fe5b00752c0931b45d61aa14540ac472b08af0752c0d5809c8b1aa14540
  bbox:
  - -72.1201718
  - 43.2586226
  - -72.1200423
  - 43.2587387
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 91b43ba4-17e2-4eb4-9131-0676409844f7
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001325 — Windswept Acres-Powers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1800 1.5-story gable cape 7x2 bays, stone foundation concrete-faced, asbestos shingles, off-center 4-panel door plain surround 4-pane transom, 6/6 sash, two interior chimneys on front slope (larger left of center, smaller south), 12x18ft 2x3-bay south section, enclosed shed porch rear/east, breezeway north to 2-car garage. Photo: long west front in snow, large chimney, gable end south.

## Match decision

Chosen 91f9b3d1 score30.0 polygon-overlap in 48-acre parcel (dist184.8m to parcel point) area109.8m2 12x9.3m long axis N-S matching 7-bay west front; assumptive identity_held. Rejected e8e4dc78 immediately north = garage via breezeway per nomination, 09db3472 218m2 north separate complex.
Anchor = footprint ring vertex-mean (-72.1201071, 43.2586807), never the NRHP point [-72.11779717196613, 43.25833196973283].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs per nomination dimensions, u at 83.7°.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: chimneys, bands, steps, dormers/porch/tower detail as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): asbestos-shingle walls darkened toward photo tone and texture changed clapboard→shingle; south section verified at southern end and its protruding part roofed (shed roof, was roofless) with regular rear windows; breezeway/2-car garage to north are separate and not modelled.

Heights eave 3.4 m / total 6.8 m (1.5-story knee-wall cape eave/ridge from photo). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.
6. Fix (stage-6, re-judge HELD 3.40): south-section and rear enclosed-porch shed roofs separated — south roof terminates at main rear wall with fascia, rear porch roof lowered (2.9->2.7 top) and started clear of south section with junction flashing post, so planes no longer intersect as triangles; 7-bay front/chimneys/rear window rhythm unchanged. Assumptive parcel identity remains noted.

## Judge reviews

# Judge review — 85001325 Windswept Acres-Powers House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Darken asbestos-shingle walls toward the photo tone and verify south section/breezeway arrangement.
footprintProblem: unsure-match

Long 7-bay west front with off-center door, two interior chimneys on front slope (larger left of center) and south section match nomination.
Rear enclosed shed porch present; garage/breezeway correctly separate.
Wall colour too pale; 6/6 sash and transom detail minimal; snow photo limits colour certainty.
Parcel-polygon identity by size/axis is assumptive; garage candidate correctly rejected.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: South-section/rear shed roofs intersect as triangular planes; verify that arrangement and the assumptive identity.
footprintProblem: unsure-match
Independent re-judge: darkened shingle texture, roofed south section and regular rear windows improve on stage 3; 7-bay front, off-centre door/transom and two front-slope chimneys are present.
Rear additions remain the weak silhouette, with shed-roof planes cutting across each other rather than reading as enclosed porch plus south section.
Mean improves 3.00 -> 3.40, below the pass bar.

## Re-judge after stage 6
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Assumptive parcel-polygon identity remains; south-section/breezeway arrangement still only size/axis-confirmed.
footprintProblem: unsure-match
Independent re-judge: candidate==stage-6 verified; south-section shed roof now terminates at main rear wall with fascia and rear porch roof is lowered/clear with junction flashing, so planes no longer intersect as triangles.
7-bay front, off-centre door/transom, two front-slope chimneys and regular rear windows retained, no regression vs stage 3. Mean improves 3.40->3.60 and meets pass bar.
