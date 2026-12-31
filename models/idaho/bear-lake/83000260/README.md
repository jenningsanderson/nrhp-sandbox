---
nrhp_ref: '83000260'
name: Taft Budge Bungalow
state: idaho
county: bear-lake
city: Paris
address: 86 Center St.
gers_id: a9c9d3c0-6e97-4bb6-a9e7-a89ebb49060b
overture_version: 2
status: finished
held_reason: null
lon: -111.4032285
lat: 42.2271535
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000260
sculpt: sculpt.py
anchor:
  lon: -111.4032285
  lat: 42.2271535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eacbd24ecdd95bc0c2340c1f111d4540eacbd24ecdd95bc04277499c151d45406c5cffaecfd95bc04277499c151d45406c5cffaecfd95bc0c2340c1f111d4540eacbd24ecdd95bc0c2340c1f111d4540
  bbox:
  - -111.403301
  - 42.227085
  - -111.403156
  - 42.227222
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000260 — Taft Budge Bungalow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (first porch fix),
`stage-6.gltf` (= candidate byte-identical; no stage-4).
Status held (re-judge 3/3/3/4/4=3.40, footprintProblem none); stage-6
near-miss fix awaiting final re-judge. No new scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Clapboard frame bungalow lateral main block, side-facing clipped gables eave returns, gable recurs over entrance to open porch inset right side; battered squared Tuscan-capitaled wood columns on coffered bases, massive entry-gable posts, solid vertical-slat balustrade; entry right of center outset left side of porch, horizontal window right of door, similar left front/west, angular oriel west on figure-four brackets, gable-end windows attic; large one-story hip-and-ridge rear section continuous siding, screened porch right rear; one corbelled chimney left of center rear slope. Photo from south.

## Match decision

Nearest a9c9d3c0 v2 dist7.4m area181m2 bbox12x15.1 fits main plus large rear section; eastern candidate is J.R. Shepherd house, rejected. Point east between houses noted.
Candidate a9c9d3c0-6e97-4bb6-a9e7-a89ebb49060b v2 score 32.6 dist 7.4m area 181.0m2.
Anchor = footprint ring vertex-mean (-111.4032285, 42.2271535), never the NRHP point
(-111.40306617099998, 42.22710982900003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north, rotated 0 deg);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where shingle gables meet siding.

Heights eave 3.6 m / total 6.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.32, 0.28, 0.25, 1],
accent [0.1, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Stage-6 fix: inset porch widened/deepened to photo scale (u1.6-6.0, 2.5m deep);
entry gable 3.2m wide, apex 4.85m breaking the 3.6m eave, solid trim pediment
with dark slope caps + entablature; two massive battered posts flanking a dark
entry door, slimmer freestanding/engaged right columns, solid slat balustrade
(south+east, cap rail, slat-gap strips) with entry gap and steps; horizontal
window right of door visible through east open bay; main roof reworked to
clipped gable (long ridge, gable-end walls with attic windows). Render-verified
S/N/E/W/plan (z-buffered, texture-aware) against the south photo.
Gaps: clipped-gable clip approximated; oriel/balustrade simplified; rear screened porch not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/2/4/4 = 3.2
Verdict: HELD
Largest discrepancy: Inset right-front porch, entry door and battered columns are not legible on south front; entry gable is a tiny triangle in roof slope
footprintProblem: none

Lateral clapboard bungalow with hip/clipped-gable roof, large rear hip section, chimney and cream siding fits 181 m2 footprint. South front is two cross-grid windows and flat column strips with no porch opening/door, oriel and solid balustrade are absent, north elevation blank. Held on features/mean.

Fix round (stage-5, candidate byte-identical, no stage-4): inset right-front porch cut open (door + horizontal window on back wall, sidewall window, battered columns on bases with capitals, solid balustrade south/east with entry gap); entry gable enlarged breaking eave; oriel brackets; north openings; plain sash. Scores/verdict unchanged pending re-judge.

Final scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: Inset right-front porch and entry gable compressed at facade edge; battered columns and solid balustrade barely legible vs photo
footprintProblem: none
Fixes partly verified: porch cut open with door/horizontal window, entry gable enlarged, oriel brackets, north openings and plain sash present. Lateral clapboard bungalow, clipped/hip roof, large rear section, chimney and 181 m2 footprint fit, but main porch feature remains weak; below pass mean.

Stage-6 fix note (scores above untouched): porch widened/deepened, entry gable at photo scale with outlined trim pediment/entablature, two massive battered posts + slimmer right columns, slatted solid balustrade, clipped-gable main roof; candidate = rounds/stage-6.gltf byte-identical, render-verified. Awaiting final re-judge.

## Final re-judge (stage-6)
Final scores: 3/3/4/4/4 = 3.6
Verdict: PASS
Largest discrepancy: Clipped-gable ends read arched/mottled-textured rather than straight clapboard gable walls, and the large plain rear hip section dominates the plan; rear screened porch absent
footprintProblem: none
Evidence: Independent z-buffered texture-aware S/N/E/W/plan/iso renders of candidate.gltf (md5 30a12d4859af0500b93c4207c4cc4960, byte-identical to rounds/stage-6.gltf; bbox height 6.4m) vs nomination Section 7 and south photo. Fixes verified: inset porch decompressed/open at u1.6-6.0 (37% of 12m facade, 2.5m deep, legible in SE iso), entry gable 3.2m wide apex 4.85m breaking 3.6m eave with trim pediment/entablature, two massive battered posts (0.62m bases) flanking dark door plus slimmer right columns, solid slat balustrade south+east with entry gap/steps, horizontal window right of door through east bay, main roof hip reworked to long-ridge clipped gable with attic gable windows, south eave cornice present. Lateral clapboard bungalow (cream texture mean RGB 0.82/0.79/0.72, dark roof), west oriel, chimney left-of-center rear slope, and large rear hip section all present; mottled gable-end texture confirmed in glTF UVs, not a painter artifact. 12x15m walls fit 181m2 footprint (rear inset 1m each side), no cap applies.
