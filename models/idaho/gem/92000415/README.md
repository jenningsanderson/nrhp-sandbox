---
nrhp_ref: '92000415'
name: Ola School
state: idaho
county: gem
city: Ola
address: 5 Ola School Rd.
gers_id: d28c9753-be55-4960-9c0e-89bd42c207ad
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2901425
lat: 44.1768065
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000415
sculpt: sculpt.py
anchor:
  lon: -116.2901425
  lat: 44.1768065
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005182fe428f125dc02a91442fa3164640aed4b32094125dc02a91442fa3164640aed4b32094125dc037a79201a01646405182fe428f125dc037a79201a01646405182fe428f125dc02a91442fa3164640
  bbox:
  - -116.290291
  - 44.176758
  - -116.289994
  - 44.176855
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000415 — Ola School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive identity convergence, point offset 36.3m. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1910 two-classroom school on hill facing north, rectangular mass with hipped roof, cupola, open front-gabled porch (square posts, four steps, non-original door), wood frame clapboard, corrugated metal roofs, metal apron obscuring foundation, mostly 1/1 double-hung sash (two west + three south partly obscured), smaller front-gabled library building at rear south connected by open porch (moved 1970s), two small outbuildings SW/NW. Photo 1 viewed (front-gabled porch center, hipped roof wings, weatherboard).

## Match decision

Chosen d28c9753 254.2m2 23.7x10.7m true dist 36.3m west of NRHP point - beyond 25m assumptive rule, accepted on identity convergence flagged: only large rectangular building at 5 Ola School Rd, with smaller 74.3m2 building south-west matching rear library and tiny outbuildings matching nomination; NRHP point appears offset east onto road/lawn. REJECTED nearer-point alternatives none (this is nearest). True distance recomputed; original score/distM not trusted.
Chosen GERS `d28c9753-be55-4960-9c0e-89bd42c207ad` v4, true dist 36.3 m, area 254.2 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.2901425, 44.1768065), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.7×10.7 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 4.2 m / total 7.6 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.9, 0.86, 0.78, 1], roof [0.55, 0.56, 0.55, 1], accent [0.35, 0.36, 0.36, 1], texture clapboard.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): open front-gabled porch on four posts with deck/steps (not enclosed entry), documented sash counts (2 west, 3 south), louvered cupola. Identity remains assumptive convergence 36.3 m from NRHP point - cap noted honestly; rear library is a separate footprint and not modelled into this outline. `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): front-gabled porch widened/deepened/raised as prominent bay on posts; taller plain 1/1 sash (meeting rail only) at documented counts; louvered cupola slats; hip eave thinned. Unsure-match cap (2) remains. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 92000415 Ola School (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Identity is assumptive convergence 36.3 m from NRHP point (254.2 m2) and open front-gabled porch is reduced to steps/flat entry
footprintProblem: unsure-match

Photo: clapboard hipped-roof school, cupola, front-gabled porch on posts, rear library. Model has hip roof, cupola and regular sash, but porch silhouette and rear library connection are weak. Fix: verify footprint identity, build porch gable/posts.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: hipped rectangular mass, louvered cupola and open post porch improved vs stage-3, but front-gabled porch is small/flat vs prominent photo bay and sash are sparse X-mullioned vs 1/1 counts
footprintProblem: unsure-match — 36.3 m from NRHP point; identity rests on convergence (only large building, rear library/outbuildings), capped at 2

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: hipped rectangular mass, louvered cupola and tall plain 1/1 sash at documented counts improved with no regression, but front-gabled porch still reads as a flat post slab rather than the prominent gabled bay in the photo
footprintProblem: unsure-match — 36.3 m from NRHP point; identity rests on convergence (only large building, rear library/outbuildings), capped at 2
