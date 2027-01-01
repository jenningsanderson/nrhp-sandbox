---
nrhp_ref: 92001190
name: Denver and Rio Grande Western Railroad Depot
state: colorado
county: mesa
city: Grand Junction
address: 119 Pitkin Ave.
gers_id: d9d3a42b-9da9-4d71-bf9e-ff2f5e9cf7fb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.569880875
lat: 39.06408045
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001190
sculpt: sculpt.py
anchor:
  lon: -108.569880875
  lat: 39.06408045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000C17E3E807B245BC091D3D7F3358843408D60E3FA77245BC06B10E6762F884340760D446076245BC0C9CA2F8331884340E5D022DB79245BC078712C3938884340C17E3E807B245BC091D3D7F335884340
  bbox:
  - -108.5700379
  - 39.0639485
  - -108.5697251
  - 39.0642158
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001190 — Denver and Rio Grande Western Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: white brick terra cotta depot two-story rectangle symmetrical bays pilasters, single-story SE wing, central entry oak doors transom round window stepped parapet two-story columns, three windows each side round-headed second.

## Match decision

score90 point-in margin58; 328m2 main, wing separate footprint rejected.
Chosen GERS `d9d3a42b-9da9-4d71-bf9e-ff2f5e9cf7fb` v1, score 90.0, dist 0.0 m,
area 328 m², margin 58.1, sources OpenStreetMap, Overture height None, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-108.569880875, 39.06408045), never the NRHP point [-108.56991337199997, 39.06413514500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.2×11.6 m block (u at -51.0°, front +v), hip roof, 2 stories.
2. Openings/features: 7 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.2 m / total 10.0 m — two-story depot form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 92001190 Denver and Rio Grande Western Railroad Depot (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2/3.5/4 = 3.10
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: central entry with round window, stepped parapet and two-story columns absent; single-story SE wing token, pilastered symmetry weak
footprintProblem: none
