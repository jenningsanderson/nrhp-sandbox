---
nrhp_ref: 09001275
name: Latuda, Frank, House
state: colorado
county: las-animas
city: Trinidad
address: 431 W. Colorado Ave.
gers_id: cdf0ba7d-d018-4a17-a472-383475ff214f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.51345085
lat: 37.1754485
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001275
sculpt: sculpt.py
anchor:
  lon: -104.51345085
  lat: 37.1754485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000EEADED92DD205AC0254C07A172964240A8C24428DB205AC0F5C76AA9729642404EBFFA2EDB205AC0B7555A907796424095AAA399DD205AC0E7D9F68777964240EEADED92DD205AC0254C07A172964240
  bbox:
  - -104.5135254
  - 37.1753732
  - -104.5133763
  - 37.1755238
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001275 — Latuda, Frank, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder (text-only): 1925 two-story Mediterranean Revival tan vitrified brick 53x54ft, complex hipped Imperial Mission red tile roof vestibule front gable, visor tile roofs one-story office/sunparlor/garage, soldier courses, multi-pane casement/double-hung concrete sills, garden wall.

## Match decision

score39 dist1m margin18; 217m2 vs 53x54ft 266m2 close.
Chosen GERS `cdf0ba7d-d018-4a17-a472-383475ff214f` v4, score 39.2, dist 0.8 m,
area 217 m², margin 18.6, sources Microsoft ML Buildings, Overture height 5.370275020599365, name None, evidence ['dist 0.8m'].
Anchor = footprint ring vertex-mean (-104.51345085, 37.1754485), never the NRHP point [-104.51347153299997, 37.17536663900006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.5×13.1 m block (u at -89.5°, front +v), hip roof, 2 stories.
2. Openings/features: 4 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.6 m / total 9.6 m — Overture 5.37m below eave; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 09001275 Latuda, Frank, House (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3.5/2.5/4/4 = 3.50
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: red tile complex hip reads well vs text, but visor-tile one-story office/sunparlor/garage wings and vestibule gable token/absent
footprintProblem: none
