---
gers_id: 2c9ad004-8020-42da-8176-89f1c1b47ee1
overture_version: '2'
footprint_problem: merged
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
eave_height_m: '3.6'
total_height_m: '7.2'
lon: '-106.9528544'
lat: '39.6454724'
anchor:
  lon: -106.9528544
  lat: 39.6454724
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000576 — First Evangelical Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1890 one-story front-gabled wood-frame Gothic church shiplap white blue-gray trim, main body ~36x25ft facing east, front vestibule projecting 4ft/8ft wide forming steeple, rear chancel projecting 5ft/10ft wide hipped roof, very steep front-gabled asphalt roof, pointed-arch stained-glass windows: two flanking vestibule front, three evenly spaced each long north/south side, pair black paneled doors pointed transom, circular vent, square shingled belfry paired pointed louvered openings front single sides, tall octagonal shingled spire wood cross. Photo 1 viewed: steep spire over narrow vestibule, round vent.

## Match decision

Chosen GERS `2c9ad004-8020-42da-8176-89f1c1b47ee1` v2, score 37.7, dist 2.3 m,
area 261 m², sources OpenStreetMap, Microsoft ML Buildings. score37.7 dist2.3m margin8.0 over 112m2 candidate north; chosen 261m2 26x10.2m far larger than text ~13.7x7.6m incl projections - footprint likely merged with later annex/parish hall west; church modelled at east end, lower annex fills west footprint, flagged.
Anchor = footprint ring vertex-mean (-106.9528544, 39.6454724), never the NRHP point
(-106.95270598799999, 39.645538782000074).

## Model / stages / palette / heights

1 steep front-gable nave east portion + lower west annex filling footprint; 2 Gothic windows sides/front, double door; 3 vestibule tower, belfry louvers, octagonal spire+cross, chancel hint. Palette white/blue-gray, dark shingle.

Heights eave 3.6 m / total 7.2 m: Nave eave 3.6/ridge 7.2m steep gable inferred; spire total ~13.1m from photo proportion.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 93000576 First Evangelical Lutheran Church (eagle, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Steep nave, vestibule tower, octagonal spire/cross and Gothic windows present, but long lower west annex (merged footprint) dilutes the 36x25ft church and belfry/vent detail is crude.
footprintProblem: merged

Footprint 26m vs ~13.7m text length, merged with annex/parish hall. White/blue-gray palette plausible.
