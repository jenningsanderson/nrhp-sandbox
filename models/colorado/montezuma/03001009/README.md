---
nrhp_ref: 03001009
name: Bauer Bank Block
state: colorado
county: montezuma
city: Mancos
address: 107 W. Grand Ave.
gers_id: 4ed3a327-90fb-475e-bed1-335a69e3b593
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.289236
lat: 37.34491225
eave_height_m: 7.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001009
sculpt: sculpt.py
anchor:
  lon: -108.289236
  lat: 37.34491225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bd0166be83125bc01a6cea3c2aac42402e7590d783125bc0008bfcfa21ac4240f96706f181125bc0300f99f221ac424088f4dbd781125bc07974232c2aac4240bd0166be83125bc01a6cea3c2aac4240
  bbox:
  - -108.289297
  - 37.344786
  - -108.289175
  - 37.345039
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001009 — Bauer Bank Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; weak/assumptive match identity; pilaster bays, parapet. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

1024-0018 Bauer Bank Block Montezuma County, CO DESCRIPTION Located in the commercial heart of Mancos on the southwest corner of Main Street and Grand Avenue, the Bauer Bank Block is a two-story, red brick and sandstone commercial structure with a full basement and a flat roof. The building has a sandstone foundation and a rectangular plan (84 feet long x 35 feet wide) with an oblique corner that faces the intersection and contains the main entrance. The brick upper walls are laid in a running bond and brick pilasters capped with stone divide the facades into bays. All of the windows on these facades are wood frame with stone lintels and lugsills. The upper story windows (double-hung sash with 1/1 lights) have a stone sill course that is interrupted by the pilasters. The pilasters also break up a stringcourse of dogtoothing above these windows and the corbelling at the cornice.

## Match decision

Chosen GERS `4ed3a327-90fb-475e-bed1-335a69e3b593` v1, score 19.7, dist 20.3 m,
area 287 m², sources OpenStreetMap. REJECT nearest 145m2 slice; nomination plan 84x35ft=25.6x10.7m matches chosen 287m2 10.8x28m footprint.
Anchor = footprint ring vertex-mean (-108.289236, 37.34491225), never the NRHP point [-108.28952137099998, 37.344999648000055].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.9×10.3 m block on footprint axes
   (u at 88.9°, front at +v), flat roof per nomination/photo.
2. Openings/features: 8 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, chimney; pilaster bays, parapet.

Heights eave 7.7 m / total 8.4 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette brick/sandstone walls [0.5, 0.28, 0.2, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 03001009 Bauer Bank Block

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 3.5/3/2/2.5/4 = 3.00 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: oblique corner entrance, pilaster bays, stone ground floor and corbelled cornice missing
footprintProblem: none
