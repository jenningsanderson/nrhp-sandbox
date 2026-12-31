---
nrhp_ref: 03001283
name: Nichols, Marion, Summer Home
state: new-hampshire
county: hillsborough
city: Hollis
address: 56 Love Lane
gers_id: 2eecfca2-d308-4c16-a746-8b1a9ed6a1c7
overture_version: 1
status: held
lon: -71.600284525
lat: 42.73461755
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001283
sculpt: sculpt.py
anchor:
  lon: -71.600284525
  lat: 42.73461755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006a5c493c6ae651c0e77283a10e5e4540f86c1d1c6ce651c0811da44c0f5e4540ce435cef6de651c0639f5b43045e4540e78efe976be651c022ca726d035e454070bac0406be651c0d482177d055e454029594e4269e651c0aa1d0fc7045e4540d6d0bcd268e651c0850daa68075e454076d6b8486be651c0559d7a49085e45406a5c493c6ae651c0e77283a10e5e4540
  bbox:
  - -71.6004599
  - 42.7344796
  - -71.6001479
  - 42.7348419
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001283 — Nichols, Marion, Summer Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1935 eclectic Tudor/Craftsman/Colonial Revival 2-story L-plan main house: N-S main block, wing east from south end (kitchen/servants/garage), weathered wood shingles, brick first-floor entrance/bay areas, slate hipped roof, east main entrance near south end with cross gable + gabled porch, 3-sided leaded bay, recessed north porch with sleeping porch above, garage doors on north face of service wing, tall brick chimney at junction. Photo 1 viewed looking SW (servants wing left, family wing right). Evidence quality: text+photos. Mapillary not used — NPS
text/photos sufficient. Heights eave 6.2 m / total 8.6 m
estimated from story count and photo proportion (no Overture height relied on).

## Match decision

Chosen GERS `2eecfca2-d308-4c16-a746-8b1a9ed6a1c7` v1, score 52.9, dist 5.4 m,
area 493.6 m², sources OpenStreetMap. confident: score 52.9, 5.4m, OSM name 'Marion Nichols Summer Home' matches; L-plan outline matches nomination. Well house/billiard outbuilding separate, not modelled.
Anchor = footprint ring vertex-mean (-71.6002845, 42.7346176), never the NRHP point
(-71.60020581499998, 42.734699840000076).

## Model / stages

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 76.3°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photo.
3. Refinement: bands/cornices, chimneys, porch/steps/bays as documented;
   lettering not modelled. Unseen elevations follow documented rhythm.
5. Stage-5 fix (judge HELD 3.00): recessed north porch added (deck, columns, rail) with enclosed sleeping porch above under a hip roof; cylindrical bay replaced by three-sided brick leaded bay; brick first floor differentiated at the entrance/bay end. Regression/detail check: render viewed, existing sash rhythm kept regular. Awaiting re-judge.

## Judge reviews

# Judge review — 03001283 Nichols, Marion, Summer Home
Judge agent: separate judge
Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Add recessed north porch with sleeping porch above and make the leaded bay three-sided; differentiate brick first-floor entrance/bay areas.
footprintProblem: none
L-plan two-story massing with slate hip roofs and service/garage wing is broadly right, but three uniform hip blocks flatten the eclectic Tudor/Craftsman/Colonial composition in photo 1.
Windows are regular generic sash on all elevations; garage doors present, but documented varied/leaded openings are not distinguished.
Cross-gable entrance porch and tall junction chimney present; sleeping porch missing and bay is a brick cylinder, not a 3-sided leaded bay.
Weathered shingle texture and slate roof correct; brick is confined to bay/chimney rather than entrance/first-floor areas.
OSM name match and L outline converge; footprintProblem none.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Differentiate the eclectic Tudor/Craftsman/Colonial composition; three uniform hip blocks and generic sash still flatten it against photo 1.
footprintProblem: none
Improvement vs prior 3.00: recessed north porch with enclosed sleeping porch above added, cylindrical bay replaced by three-sided brick leaded bay, brick first floor differentiated at entrance/bay end.
Regression check vs stage 3: existing sash rhythm kept regular, tall junction chimney and cross-gable entrance retained, no silhouette regression.
Held below 3.5 on massing/openings specificity despite the correct L-plan footprint.
