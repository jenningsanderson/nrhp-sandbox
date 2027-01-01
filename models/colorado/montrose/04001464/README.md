---
nrhp_ref: 1049396
name: Silesca Ranger Station
state: colorado
county: montrose
city: Grand Mesa
address: Grand Mesa, Uncompahgre and Gunnison National Forest
gers_id: e032c885-5347-435f-a75b-02e6884e9ec7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.12539375
lat: 38.332264
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001464.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001464.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001464
sculpt: sculpt.py
anchor:
  lon: -108.12539375
  lat: 38.332264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000BC40498105085BC055867137882A4340E5B9BE0F07085BC06DAE9AE7882A43400890A16307085BC0081D7409872A4340C7D45DD905085BC0F1F44A59862A4340BC40498105085BC055867137882A4340
  bbox:
  - -108.125451
  - 38.332225
  - -108.125336
  - 38.332303
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001464 — Silesca Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Rustic log ranger station combination building concrete foundation wood/log walls wood/metal roof stone chimney, porch steps; pump house/barn/corral/dwelling foundation not modelled.

## Match decision

assumptive nearest score27 dist13m 56m2/8.6x6.6m log cabin scale; flagged.
Chosen GERS `e032c885-5347-435f-a75b-02e6884e9ec7` v4, score 27.2, dist 12.8 m,
area 56 m², margin 27.2, sources Microsoft ML Buildings, Overture height None, name None, evidence ['dist 12.8m'].
Anchor = footprint ring vertex-mean (-108.12539375, 38.332264), never the NRHP point [-108.12534912899997, 38.33240445400003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.6×6.6 m block (u at -15.6°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.2 m / total 5.4 m — one-story log form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 04001464 Silesca Ranger Station (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/3.5/3.5 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: log combination building, stone chimney and porch read well; windows oversized and log coursing palette-only
footprintProblem: none — assumptive match
