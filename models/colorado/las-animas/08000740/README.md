---
nrhp_ref: 08000740
name: White School
state: colorado
county: las-animas
city: Kim
address: Jct. of Co. Rd. 191 and Co. Rd. 30
gers_id: dd2727e9-c11b-408c-92c9-5a84194db32c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.40920885
lat: 37.2062856
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000740
sculpt: sculpt.py
anchor:
  lon: -103.40920885
  lat: 37.2062856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000D4D1713532DA59C0968EDE15669A424095922FB22EDA59C0A8F9CF3F669A4240182C30BF2EDA59C02A14330C699A4240576B724232DA59C018A941E2689A4240D4D1713532DA59C0968EDE15669A4240
  bbox:
  - -103.4093176
  - 37.2062404
  - -103.4091001
  - 37.2063308
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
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

# 08000740 — White School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF not digitized (text-only): one-story rectangular stone rural school gable roof central entry gabled end, large double-hung windows grouped south side, WPA stone addition/barn context.

## Match decision

score38 dist2m; 180m2/19x9.4m incl addition.
Chosen GERS `dd2727e9-c11b-408c-92c9-5a84194db32c` v4, score 37.8, dist 2.2 m,
area 180 m², margin 37.8, sources Microsoft ML Buildings, Overture height None, name None, evidence ['dist 2.2m'].
Anchor = footprint ring vertex-mean (-103.40920885, 37.2062856), never the NRHP point [-103.40917113999996, 37.20622367100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.0×9.4 m block (u at 1.7°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.4 m / total 5.8 m — one-story school form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 08000740 White School (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: gable stone school massing matches text but roof has notch/valley artifact and grouped south windows irregular/triangular in render
footprintProblem: none
