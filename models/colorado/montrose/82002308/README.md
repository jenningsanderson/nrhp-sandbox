---
nrhp_ref: 82002308
name: Denver and Rio Grande Depot
state: colorado
county: montrose
city: Montrose
address: 20 N. Rio Grande Ave.
gers_id: 30141ce7-3cde-47fa-8279-be8ea730c93c
overture_version: 3
status: finished
held_reason: null
lon: -107.8799101090909
lat: 38.47804410909091
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002308
sculpt: sculpt.py
anchor:
  lon: -107.8799101090909
  lat: 38.47804410909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000C00000059164CFC51F85AC07358D06A373D4340285BC93354F85AC08BA0D6D9353D4340244B411251F85AC0E40A39002C3D43401E77007A50F85AC0FBD63D682C3D4340489A893350F85AC0DE4D017A2B3D4340250FFA884EF85AC072AB7BBF2C3D43408AA658DA4EF85AC0D72835C52D3D434019A9F7544EF85AC05F3A52222E3D4340A8188CB64FF85AC0877945A6323D43408FBC186F50F85AC0204C4002353D43407D65941D51F85AC0F7425C94343D434059164CFC51F85AC07358D06A373D4340
  bbox:
  - -107.8801393
  - 38.4778893
  - -107.879781
  - 38.4782537
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002308 — Denver and Rio Grande Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Mission depot one story arched arcades three sides east 9 bays west 11, concrete wainscot stucco walls stepped/curvilinear parapets brick string, terra cotta tile gable/hip roof two chimneys half-round parapet windows.

## Match decision

score90 point-in name museum margin71; 607m2.
Chosen GERS `30141ce7-3cde-47fa-8279-be8ea730c93c` v3, score 90.0, dist 0.0 m,
area 607 m², margin 70.7, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.724756717681885, name 'Montrose County Historical Museum', evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-107.8799101090909, 38.47804410909091), never the NRHP point [-107.87991308799997, 38.47803842500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.0×16.6 m block (u at -63.4°, front +v), hip roof, 1 story.
2. Openings/features: 9 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.8 m / total 7.6 m — Overture 5.72m mid-roof; form eave/total.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 82002308 Denver and Rio Grande Depot (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/4/4.5 = 3.60
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: PASS
Largest discrepancy: terra-cotta tile roof and arcade columns read well; stepped/curvilinear parapets and half-round parapet windows absent, arched bays sparse on end
footprintProblem: none
