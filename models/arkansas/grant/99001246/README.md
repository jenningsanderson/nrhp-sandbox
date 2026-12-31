---
nrhp_ref: '99001246'
name: Koon House
state: arkansas
county: grant
city: Sheridan
address: 3004 AR 167
gers_id: d3f62522-f584-49bd-8df1-09b1ff10e672
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.399146
lat: 34.267584
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001246
sculpt: sculpt.py
anchor:
  lon: -92.399146
  lat: 34.267584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000076c075c58c1957c0da1ebde13e224140ad69de718a1957c0da1ebde13e224140ad69de718a1957c0f6cfd3804122414076c075c58c1957c0f6cfd3804122414076c075c58c1957c0da1ebde13e224140
  bbox:
  - -92.399217
  - 34.267544
  - -92.399075
  - 34.267624
publishable: false
footprint_problem: complex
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

# 99001246 — Koon House #4

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; photos viewed in Text PDF; Photos PDF placeholder/not digitized separately)

Koon House #4: single-story intersecting-gable residence of relatively small vertical logs, irregular plan, recessed porches at northwest and southeast corners, small brick chimney through ridgeline toward eastern/rear elevation, brick piers, asphalt shingle roof, western front recessed porch beneath main gable pediment, three-over-one wood windows (three large on south side-gable wall, central on south end gable, smaller one-over-one east), eastern recessed porch with single-leaf entrance. Photo viewed (Text PDF p.10): intersecting gables, vertical-log walls, recessed porch, triple window group.

## Match decision

Chosen GERS `d3f62522-f584-49bd-8df1-09b1ff10e672` v4, score 37.7, dist 2.3 m,
area 115.5 m², sources Microsoft ML Buildings. score 37.7 (>=34), dist 2.3m, area 115.5m2, margin 12.1; 13.1x8.8m rectangle fits small log house. DUPLICATE GERS flagged: same footprint is nearest for 99001247 Koon #3 (12.6m) - assigned here on distance/address sequence (3004 AR 167); #3 reported unmatched, not double-sculpted.
Anchor = footprint ring vertex-mean (-92.39914600, 34.26758400), never the NRHP point
(-92.39924239599998, 34.267555738000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0.0°), roof form per nomination.
2. Openings/features: bay rhythm, doors/windows/porch per Section 7/photos.
3. Refinement: columns/piers, chimneys, bands, steps as documented.

Heights eave 2.9 m / total 4.6 m from nomination/photo proportion.
Palette wall [0.62, 0.52, 0.4, 1], roof [0.3, 0.28, 0.27, 1], accent [0.48, 0.3, 0.24, 1], texture vertical log.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 99001246 Koon House #4 (arkansas/grant)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: duplicate-GERS assignment (same footprint nearest for Koon #3) and recessed NW/SE porches/intersecting gables read weakly
footprintProblem: complex

Small single-storey vertical-log house with intersecting gables, recessed front porch on columns, small brick chimney and brown log palette matches photo in kind; footprint size fits. South triple 3/1 windows and eastern recessed porch/entrance are not clearly legible. Identity is by distance/address sequence only — #3 not double-sculpted, correctly flagged.

Regression/detail: openings sparse, regularity partial; chimney present, no dormers/signage invented; porch columns present but recess depth weak.
