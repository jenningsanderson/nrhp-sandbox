---
nrhp_ref: '84003439'
name: Texas County Courthouse
state: oklahoma
county: texas
city: Guymon
address: 319 N. Main St.
gers_id: 98153aac-1e35-46b2-bc3f-5d3e7d23648c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.48110995
lat: 36.68142798
eave_height_m: 14.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003439
sculpt: sculpt.py
anchor:
  lon: -101.48110995
  lat: 36.68142798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000005961238c85e59c028a897ce3d5742409d4830d5cc5e59c05d3123bc3d57424079ce71c9cc5e59c09706d90d365742403f32c280ca5e59c067823c16365742403311db82ca5e59c0792fad3c375742400b9b012ec85e59c0de6ae7453757424005961238c85e59c028a897ce3d574240
  bbox:
  - -101.481252
  - 36.6813371
  - -101.480968
  - 36.6815737
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003439 — Texas County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held exact-name reassigned, theatre rejected. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1927 four-story Texas County Courthouse 90x84 ft, red matt-face brick running bond, front entrance north with classical pediment/cartouche, fourth-floor jail set back, pediments over second-story windows all elevations, buff stone water table/frieze, vertical pilaster strips separating fenestration floors1-2, triple stationary metal windows (first floor bricked in 1974). Photo: front triple-window bays, setback top floor.

## Match decision

Chosen GERS `98153aac-1e35-46b2-bc3f-5d3e7d23648c` v1, score 25.0, dist 78.3 m,
area 602.4 m², sources OpenStreetMap. point-in candidate rejected: named 'Guymon Community Theatre' 42.8x14.7m wrong building; chosen exact-name 'Texas County Courthouse' score25.0 dist78.3 area602.4, 25.4x26.1m vs nomination 27.4x25.6m; identity_held name-reassigned.
Anchor = footprint ring vertex-mean (-101.48110995, 36.68142798), never the NRHP point
(-101.48110086999998, 36.682281156000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.4×25.9 m block on footprint axes
   (u at 0°, centre offset 0,3.0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 14.0 m / total 16.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: saturated red brick, enlarged classical pediment/cartouche, window pediments, pilasters and buff trim. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 84003439 Texas County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/2/3 = 2.6
Verdict: HELD
Largest discrepancy: exact-name reassignment 78.3m from NRHP point (theatre at point rejected); classical pediment/cartouche, window pediments, pilaster strips and buff stone trim barely read, red brick pale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Four-storey courthouse with setback jail floor and triple-window bays present, footprint size fits 90x84ft, but facade hierarchy flattened.
Regression/detail check: Triple windows regular, setback top present, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: exact-name reassignment 78.3m from NRHP point (theatre at point rejected); classical pediment/cartouche, window pediments, pilaster strips and buff stone trim barely read, red brick pale
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (saturated red brick, enlarged classical pediment/cartouche, window pediments, pilasters and buff trim). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
