---
nrhp_ref: 80000293
name: Bradford Town Hall
state: new-hampshire
county: merrimack
city: Bradford
address: W. Main St.
gers_id: 9ef575ce-0148-4b3c-9961-ea356f2e8313
overture_version: 1
status: finished
lon: -71.9605873
lat: 43.26927214166667
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000293
sculpt: sculpt.py
anchor:
  lon: -71.9605873
  lat: 43.26927214166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000057ba168879fd51c0a3c453347ba245404a0625717bfd51c002fb9e477ba245405c4304777bfd51c0fd570c0d7aa245400282397a7cfd51c0f7521d177aa245405bb395977cfd51c0958be72274a24540026ecca17bfd51c09b90d61874a24540566c27a57bfd51c0366f415b73a24540f82a436678fd51c0f57fb33973a24540b752be5678fd51c06aec5c6276a245404095891178fd51c0acadd85f76a24540d43d570078fd51c0e5e72bed79a2454069f7f58d79fd51c0f11f1cfd79a2454057ba168879fd51c0a3c453347ba24540
  bbox:
  - -71.9607295
  - 43.2691414
  - -71.9604493
  - 43.2693872
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000293 — Bradford Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1863 two-and-half-storey frame town hall, five bays, three chimneys; three central bays form projecting pavilion, 9/6 sash first storey, 9/9 second, pavilion cornice returns suggesting pediment, bull's-eye window with four keystones in gable, double six-panel front doors flanked by pilasters under later pediment, Doric corner pilasters, frieze band, 12/12 and 12/8 sash elsewhere; 1906 stage addition, fire escapes. Photo 1 (north front) viewed: white clapboard, dark shingle roof.

## Match decision

confident reassignment: REJECTED top candidate 054d577d 127m2/3.9m and fabba4fe 162m2/9.2m (small neighbouring blocks west, too small for 5-bay 2.5-storey hall); chosen named 'Bradford Town Hall' 510m2, score 34.4, dist 30.6m, exact name + pavilion protrusion on north edge of outline + institutional scale converge. Chosen GERS `9ef575ce-0148-4b3c-9961-ea356f2e8313` v1, score 34.4,
dist 30.6 m, area 510 m². Anchor = footprint ring
vertex-mean (-71.9605873, 43.26927214166667), never the NRHP point [-71.96110394399994, 43.269330231000026].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.

Eave 7.0m/total 10.6m: 2.5 storeys + steep gable from Photo 1 proportion; no Overture height. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 80000293 Bradford Town Hall
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 4/4/4/4/4 = 4.00
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Add east/west fire escapes and trim chimney heights to total height; otherwise pavilion/front read is accurate.
footprintProblem: none
Five-bay 2.5-storey frame hall with projecting 3-bay pedimented pavilion, bull's-eye disc in gable, double door with pilasters/applied pediment, Doric corner pilasters and frieze band matches text/photo.
Window rhythm regular: pavilion 3-over-2+door, flanking bays, 3 per side; three chimneys present though modelled to 11-11.4 m vs 10.6 m total.
1906 stage/rear addition included; fire escapes and TOWN HALL sign absent (sign acceptable).
Exact-name reassignment with pavilion protrusion on outline; plan fills 510 m2 footprint credibly.
