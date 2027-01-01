---
nrhp_ref: 82004860
name: Rock Creek Stage Station
state: colorado
county: routt
city: Toponas
address: E of Toponas off CO 84
gers_id: a882d767-395b-401a-bf70-7221814c8aa8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.6456318
lat: 40.057159975
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004860
sculpt: sculpt.py
anchor:
  lon: -106.6456318
  lat: 40.057159975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052C6095D53A95AC08A44FC1E500744402A3927F650A95AC0D1521E824F074440A75A0BB350A95AC0235FAEEA51074440D0E7ED1953A95AC04791B5865207444052C6095D53A95AC08A44FC1E50074440
  bbox:
  - -106.6457131
  - 40.0571139
  - -106.6455505
  - 40.057206
publishable: false
footprint_problem: unverified-identity
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004860 — Rock Creek Stage Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 3-bay 2-story hand-hewn log stage station rectangular, V-notched corners, wide door openings each wall, long narrow upper windows, moderately pitched gable roof log-filled gable ends plank sheathing, animals ground/people loft, evidence of balcony/deck.

## Match decision

only candidate: score7.2 dist32.8m, 105m2/12.7x8.2m fits unusually large log station in photo; no competing footprint. Assumptive/held identity — distance exceeds 25m rule, flagged.
Chosen GERS `a882d767-395b-401a-bf70-7221814c8aa8` v1, score 7.2, dist 32.8 m,
area 105 m², margin 7.2, sources OpenStreetMap, Overture height None, name None, evidence [].
Anchor = footprint ring vertex-mean (-106.6456318, 40.057159975), never the NRHP point [-106.64552454099999, 40.057483184000034].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×8.2 m block (u at -9.4°, front +v), gable_u roof, 2 stories.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 5.2 m / total 7.4 m — two-story log form/photo.
Gaps/inference: balcony not modelled (evidence only); wide barn doors as door openings front. Mapillary not used.

## Judge reviews

# Independent judge — 82004860 Rock Creek Stage Station (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/2.5/2.5/3.5/3 = 3.00
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: wide door openings on each wall and long narrow upper windows replaced by small regular square windows; log V-notching/balcony evidence not legible
footprintProblem: unverified-identity — sole candidate 32.8m away, below decision rule
