---
nrhp_ref: '86000442'
name: First National Bank of Adams
state: minnesota
county: mower
city: Adams
address: 322 Main St.
gers_id: 2d547d5b-14ee-4136-9807-605c4918fa0b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.7189491
lat: 43.5672763
eave_height_m: 7.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000442.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000442.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000442
sculpt: sculpt.py
anchor:
  lon: -92.7189491
  lat: 43.5672763
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000099fad40c042e57c08d89833a9bc84540edfe6783022e57c0d44fee2d9bc84540f3035779022e57c032c280ca9dc845409fffc302042e57c0ebfb15d79dc8454099fad40c042e57c08d89833a9bc84540
  bbox:
  - -92.7189972
  - 43.5672264
  - -92.7186961
  - 43.5673169
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000442 — First National Bank of Adams

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Purcell & Elmslie bank 60x30ft, two stories+basement, rough Oriental red Roman brick, soldier courses, multicolour glazed terracotta; symmetrical south front set back on raised parterre, central entry flanked projecting brick piers/portico with terracotta capitals flat roof, stoops/lamp standards, large central second-story window (stained glass, now glass block), three casements each side steel muntins; west facade repeats piers/casements with large stained-glass window. Photo viewed (west/south corner, later addition east).

## Match decision

identity_held fragmented: ML splits bank into west fragment score32.4 dist7.6m 67m2 and east fragment 29.7/10.3m 50m2, together spanning documented 60x30ft; both embedded in FOOTPRINTS, primary GERS west fragment. North/east candidates rejected as additions/neighbours.
Chosen GERS `2d547d5b-14ee-4136-9807-605c4918fa0b` v4, score 32.4, dist 7.6 m, area 67.1 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.7189491, 43.5672763), never the NRHP point [-92.71884450499994, 43.567370297000025].
Frame 18.3×9.1 m at 178.74°, front at +v, centre offset (0, 0).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 7.2 m / total 8.0 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.48, 0.26, 0.2, 1], roof [0.25, 0.24, 0.23, 1], accent [0.65, 0.45, 0.3, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86000442 First National Bank of Adams

Scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: footprint is fragmented into two ML pieces (west 67 m2 + east 50 m2); primary GERS is only one fragment of the documented 60x30 ft bank
footprintProblem: one-of-several

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: Purcell & Elmslie red Roman brick bank, symmetrical south front, central entry between projecting piers with terracotta capitals, large central second-story window, three casements each side of entry, west large stained-glass window, raised parterre. Model captures all of these with correct dark-red brick and soldier-course bands; terracotta ornament and lamp standards simplified. Identity/dimensions are convincing but footprint representation is fragmented.

Regression/detail check: Casement rhythm regular and documented; no invented dormers/chimneys beyond a small rear chimney. Silhouette flat parapet correct; piers read as piers, not columns.
