---
nrhp_ref: '86000867'
name: Freund Store
state: minnesota
county: mower
city: Adams
address: Co. Hwy. 7
gers_id: ad412056-f078-4ea4-a4f2-4eb9537b68c0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.76927055
lat: 43.50508375
eave_height_m: 7.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000867
sculpt: sculpt.py
anchor:
  lon: -92.76927055
  lat: 43.50508375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000db55a3b23c3157c011493ec0a4c045401daa29c93a3157c0d58cb1b8a4c0454077ad73c23a3157c0a4b4ed6aa8c045403459edab3c3157c0df707a72a8c04540db55a3b23c3157c011493ec0a4c04540
  bbox:
  - -92.7693297
  - 43.5050269
  - -92.7692114
  - 43.5051406
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000867 — Freund Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Freund store+house L complex, wood frame clapboard, cornerboards, corniced moldings, wide frieze paired brackets, sandstone foundation: store two tall stories hipped roof narrow front, symmetrical, intact storefront fluted corner pilasters/finials, display windows, central angled entry glass transom, platform porch; attached house two shorter stories hipped, long side to street, paired windows, central door small gabled portico (original full porch replaced). Photo viewed (store front/side).

## Match decision

identity_held assumptive: 564m2 north candidate rejected as church/school complex immediately north per nomination; chosen 118m2 score17.7 dist22.3m fits narrow-front deep store. Attached house not in chosen footprint - omitted and flagged; identity/footprint unverified.
Chosen GERS `ad412056-f078-4ea4-a4f2-4eb9537b68c0` v4, score 17.7, dist 22.3 m, area 118.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.76927055, 43.50508375), never the NRHP point [-92.76954423699999, 43.50526483200008].
Frame 12.47×9.42 m at 89.41°, front at +v, centre offset (0.0, -0.0).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 7.8 m / total 10.0 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.25, 0.24, 0.23, 1], accent [0.4, 0.3, 0.22, 1], texture wood.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86000867 Freund Store

Scores: 2/3/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: attached house half of the store+house L complex is omitted, and identity is assumptive (score 17.7, 22.3 m) with the chosen footprint unverified
footprintProblem: unsure-match

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: wood-frame clapboard store (two tall stories, hipped roof, narrow symmetrical storefront, display windows, central angled entry, platform porch, brackets/frieze) attached to a two-story house with long side to street. Model storefront, upper pair, hip roof, brackets and white clapboard match the store photo, but the house is missing entirely, storefront pilasters/finials/angled entry are simplified, and side upper windows are invented where photo side is largely blank.

Regression/detail check: Front windows regular/symmetrical as documented; invented side rhythm fails detail check. Silhouette hip roof correct for store alone, incomplete for the listed complex.
