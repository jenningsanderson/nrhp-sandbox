---
nrhp_ref: 98001554
name: Jefferson Denver South Park and Pacific Railroad Depot
state: colorado
county: park
city: Jefferson
address: Jct. of US 285 and Cty. Rd. 35
gers_id: f590156f-9585-4382-b814-d62a363f9499
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.80105879999999
lat: 39.377178375
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001554.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001554.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001554
sculpt: sculpt.py
anchor:
  lon: -105.80105879999999
  lat: 39.377178375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002BC3B81B44735AC03311DB824AB04340A049079046735AC06BC07BA246B04340FA5289FC44735AC02AF1CA3F44B0434085CC3A8842735AC08801012148B043402BC3B81B44735AC03311DB824AB04340
  bbox:
  - -105.8011818
  - 39.3770828
  - -105.8009358
  - 39.3772739
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001554 — Jefferson Denver South Park and Pacific Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: c.1880 Late Victorian Stick combination depot one-story frame horizontal siding, broad gable roof wide eaves brackets, end door transom sign, platform doors/windows, wainscot band.

## Match decision

score39 dist1m margin15; 213m2 oversize incl platform flagged.
Chosen GERS `f590156f-9585-4382-b814-d62a363f9499` v2, score 39.2, dist 0.8 m,
area 213 m², margin 14.8, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.055245876312256, name None, evidence ['dist 0.8m'].
Anchor = footprint ring vertex-mean (-105.80105879999999, 39.377178375), never the NRHP point [-105.80107413899998, 39.37725046600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.4×11.5 m block (u at 45.4°, front +v), gable_u roof, 1 story.
2. Openings/features: 5 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 6.4 m — Overture 4.06m ~eave; ridge form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 98001554 Jefferson Denver South Park and Pacific Railroad Depot (park County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/2.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: broad gable depot stretched oversize; wide-eave brackets, end sign/transom and Stick wainscot band weak, platform openings generic
footprintProblem: oversize
