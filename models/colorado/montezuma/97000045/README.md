---
nrhp_ref: 97000045
name: Wrightsman House
state: colorado
county: montezuma
city: Mancos
address: 209 Bauer Ave.
gers_id: 64030d21-3b2a-422a-a463-1e171ee08ca1
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.290714625
lat: 37.345753
eave_height_m: 6.8
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000045
sculpt: sculpt.py
anchor:
  lon: -108.290714625
  lat: 37.345753
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b1db679599125bc0056b9c4d47ac4240d4635b069c125bc094f7713447ac42407b32ffe89b125bc045a165dd3fac42401b1021ae9c125bc0742502d53fac42403352efa99c125bc0518369183eac4240e71c3c139a125bc0c2f693313eac4240b7989f1b9a125bc0446d1b4641ac424029266f8099125bc014e97e4e41ac4240b1db679599125bc0056b9c4d47ac4240
  bbox:
  - -108.290813
  - 37.345645
  - -108.290619
  - 37.345926
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 1.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000045 — Wrightsman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; evidence text+photos; tudor gables, porch. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos; Section 7 read where digitized, photo sheet viewed where digitized)

The two and a half story house has a basement and a wide, partially inset, full-width front porch. There is a decorative half-timbering effect in the gambrel end above the porch. The multi-planed roof line, covered with standing seam metal and capped with three finials, is a profusion of gambrel and hipped roofs punctuated by eyebrow, hipped, and shed roof dormers. Four sandstone chimneys, two with metal caps, pierce the roof's eastern slopes and the ridge. The majority of windows are flat arched, double hung with an upper sash of leaded diamond lights above a single light sash. The windows of the stone construction are large with stone lugsills, while the windows in the shingled portion are smaller with an architrave trim and a decorative crown.

## Match decision

Chosen GERS `64030d21-3b2a-422a-a463-1e171ee08ca1` v3, score 33.8, dist 6.2 m,
area 396 m², sources OpenStreetMap, Microsoft ML Buildings. score 33.8 dist 6.2m area 396m2 margin 8.5.
Anchor = footprint ring vertex-mean (-108.290714625, 37.345753), never the NRHP point [-108.29084231799999, 37.34593105700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.6×14.9 m block on footprint axes
   (u at 90.9°, front at +v), gable roof per nomination/photo.
2. Openings/features: 8 front bays × 2 stories, arch openings, central door;
   side/rear rhythm follows documented front where unseen.
3. Refinement: cornice/foundation bands, stringcourse, porch, chimney, dormers; tudor gables, porch.

Heights eave 6.8 m / total 11.9 m from nomination stories/form and
photo proportion (see sculpt.py SPEC note). Palette wood/stucco walls [0.7, 0.6, 0.48, 1], roof [0.32, 0.3, 0.3, 1].
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge review — 97000045 Wrightsman House

Independent judge (did not sculpt this model), Colorado tranche F, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: 2/3/1.5/3/2.5 = 2.40 (massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: gambrel/hip multi-plane roof, dormers, half-timbering and inset porch collapsed into plain long gable; footprint oversize
footprintProblem: too-big
