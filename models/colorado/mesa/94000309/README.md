---
nrhp_ref: 94000309
name: Devils Kitchen Picnic Shelter
state: colorado
county: mesa
city: Grand Junction
address: Colorado National Monument
gers_id: a23febde-5bfa-43ca-b6e9-3435b09a8f82
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.63377542
lat: 39.032838170000005
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000309
sculpt: sculpt.py
anchor:
  lon: -108.63377542
  lat: 39.032838170000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000B0000007616629A8E285BC086A11F5734844340D57ABFD18E285BC0E3DF675C3884434081ECF5EE8F285BC04EF27E3738844340ECE703B88F285BC0806E1E3D34844340278AEB7390285BC0635BABE2328443401B35BADE91285BC0D472B1B3328443403E8166C691285BC076148CEF30844340877EB78A8F285BC034AF343A318443407C04487E8E285BC03938222933844340529CA38E8E285BC01B61F657348443407616629A8E285BC086A11F5734844340
  bbox:
  - -108.6339032
  - 39.0327434
  - -108.6336971
  - 39.03297
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000309 — Devils Kitchen Picnic Shelter

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Devils Kitchen picnic shelter one-story irregular native red sandstone cedar shake roof CCC NPS Rustic, open shelter bays massive stone fireplace/chimney terrace.

## Match decision

score36 dist4m margin36; 204m2 shelter+terrace.
Chosen GERS `a23febde-5bfa-43ca-b6e9-3435b09a8f82` v1, score 36.3, dist 3.7 m,
area 204 m², margin 36.3, sources OpenStreetMap, Overture height None, name None, evidence ['dist 3.7m'].
Anchor = footprint ring vertex-mean (-108.63377542, 39.032838170000005), never the NRHP point [-108.63371571499994, 39.03274301600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.7×17.9 m block (u at -85.2°, front +v), gable_u roof, 1 story.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.4 m / total 5.6 m — one-story shelter form/photo.
Gaps/inference: open bays as wide windows. Mapillary not used.

## Judge reviews

# Independent judge — 94000309 Devils Kitchen Picnic Shelter (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2/2.5/4/3.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: open shelter bays modelled as closed block with small windows; massive stone fireplace/chimney token, terrace absent
footprintProblem: none
