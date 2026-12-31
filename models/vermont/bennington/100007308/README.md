---
nrhp_ref: '100007308'
name: Sheldon Store
state: vermont
county: Bennington
city: Rupert
address: VT153, Rupert Mountain, West Pawlet, and Youlin Rds.
gers_id: 06c46e51-507a-4184-8b7d-4fc6d860ba6a
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; NPS not digitized,
  substitute sources only: long 2-story gable store massing, rebuilt front porch with posts/rails, sign
  band, storefront rhythm and hall windows now read. Remaining: side elevation is mostly blank with only
  three windows, gable-front store windows are oversize hourglass shapes, porch roof is a thin slab, and
  no storefront/porch detailing is verifiable from substitute evidence.'
lon: -73.2243355
lat: 43.258480000000006
eave_height_m: 6.6
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007308
  substitute: Rupert Village Trust / Preservation Trust of Vermont (NPS pdfhost not digitized)
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; NPS not digitized,
    substitute sources only: long 2-story gable store massing, rebuilt front porch with posts/rails, sign
    band, storefront rhythm and hall windows now read. Remaining: side elevation is mostly blank with
    only three windows, gable-front store windows are oversize hourglass shapes, porch roof is a thin
    slab, and no storefront/porch detailing is verifiable from substitute evidence.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -73.2243355
  lat: 43.258480000000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa5e43705c4e52c0d658c2da18a14540a6d0798d5d4e52c0242a543717a145407e8b4e965a4e52c0b55208e412a14540d2191879594e52c06781768714a14540fa5e43705c4e52c0d658c2da18a14540
  bbox:
  - -73.22446
  - 43.258389
  - -73.224211
  - 43.258571
publishable: false
---

# 100007308 — Sheldon Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 ff5a9ed6919f999c8f7c80e8fc1bfddb), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- c.1890 farmers' exchange/Grange hall, later Sheldon General Store: 2-story frame store with front porch, store below and hall above (substitute: Rupert Village Trust/Preservation Trust; NPS pdfhost not digitized).
- Original characteristics/fixtures largely intact; porch and roof repairs documented in Bruhn grant.

## Match decision

matched score 90, point-in-footprint at VT 153/Rupert Mountain Rd junction. Footprint problem: none.
Anchor = footprint ring vertex-mean (-73.2243355, 43.258480000000006), never the NRHP point.
Eave 6.6m, total 8.9m; Overture height 8.9.

Materials gap/substitute: Rupert Village Trust / Preservation Trust of Vermont (NPS pdfhost not digitized)

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 2.5, features 3, materials_color 3.5,
footprint_fit 4). Largest discrepancy: NPS not digitized, substitute sources only: long 2-story gable store massing is right but front porch is a thin slab on stick columns, storefront/hall fenestration is sparse (few upper windows, blank rear/side stretches), and no sign band, porch detailing or storefront rhythm is readable.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Front porch rebuilt from a thin slab on sticks: sloped shed porch roof, deep fascia/entablature, square posts and balustrade rails on front and returns. Sign band added over a proper storefront rhythm (large store windows flanking a central door), regular hall windows above, corner pilasters and cornice band; side/rear walls given a regular two-row fenestration rhythm and a gable hall window.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 ff5a9ed6919f999c8f7c80e8fc1bfddb). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
