---
nrhp_ref: 12001081
name: Bell and Canant Mercantile--Crossan's M and A Market
state: colorado
county: routt
city: Yampa
address: 101 Main St.
gers_id: e0793729-6d67-4a8c-97b8-9512eeb23e46
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.90843939999999
lat: 40.15155325
eave_height_m: 6.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001081
sculpt: sculpt.py
anchor:
  lon: -106.90843939999999
  lat: 40.15155325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000DD2AE33A21BA5AC0019BBD7D671344400A6C297B26BA5AC0D74922A0671344401088218326BA5AC03EBFDEB364134440E346DB4221BA5AC067107A9164134440DD2AE33A21BA5AC0019BBD7D67134440
  bbox:
  - -106.9086006
  - 40.1515066
  - -106.9082782
  - 40.1515999
publishable: false
footprint_problem: oversize-merged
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

# 12001081 — Bell and Canant Mercantile--Crossan's M and A Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder/not digitized (text-only): 1903 two-story 60x31ft False Front Commercial, wood frame white horizontal lap siding, front-gable metal ProPanel roof behind pedimented gable parapet, recessed central double entry flared walls transom flanked by storefront windows, wooden beam/stone slab foundation.

## Match decision

score90 point-in-footprint margin67.9; 270m2/27.3x9.9m vs documented 173m2 18.3x9.4m — length oversize/merged flagged.
Chosen GERS `e0793729-6d67-4a8c-97b8-9512eeb23e46` v2, score 90.0, dist 0.0 m,
area 270 m², margin 67.9, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.535355806350708, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.90843939999999, 40.15155325), never the NRHP point [-106.90847079399998, 40.15152568100007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.3×9.9 m block (u at -1.0°, front +v), falsefront roof, 2 stories.
2. Openings/features: 3 front/back bays, 6 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.6 m / total 8.6 m — two-story false-front/photo-less text proportion; Overture 3.54m is one-story, rejected.
Gaps/inference: pediment simplified to false-front parapet; upper windows regular. Mapillary not used.

## Judge reviews

# Independent judge — 12001081 Bell and Canant Mercantile--Crossan's M and A Market (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/2.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: false-front parapet present but pediment and recessed central double entry with flared walls/transom weak; merged length stretches storefront rhythm
footprintProblem: oversize-merged — 27.3m length vs documented 60ft
