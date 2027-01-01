---
nrhp_ref: 03000196
name: Sherman and Ross Block Building
state: colorado
county: montrose
city: Montrose
address: 232-236 Main St.
gers_id: 784184c1-7577-4689-81ed-36490ca43cfd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.8778308
lat: 38.4782635
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000196
sculpt: sculpt.py
anchor:
  lon: -107.8778308
  lat: 38.4782635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000C505FB0A2DF85AC0C9827813323D4340CC58D9E32AF85AC032B7312C353D43402FB07DB72FF85AC010DC92663D3D4340285D9FDE31F85AC0A7A7D94D3A3D4340C505FB0A2DF85AC0C9827813323D4340
  bbox:
  - -107.8780438
  - 38.4780907
  - -107.8776178
  - 38.4784363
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

# 03000196 — Sherman and Ross Block Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1910 two-story rectangular brick block 50x85ft double storefront central apartment entry awnings transoms, eight second windows name plaque sandstone sill, corbelled cornice crown caps vents.

## Match decision

score90 point-in margin53; 590m2 vs 50x85ft 395m2 oversize merged flagged.
Chosen GERS `784184c1-7577-4689-81ed-36490ca43cfd` v1, score 90.0, dist 0.0 m,
area 590 m², margin 53.3, sources OpenStreetMap, Overture height None, name None, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-107.8778308, 38.4782635), never the NRHP point [-107.87791644499998, 38.478267714000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.9×15.5 m block (u at -47.2°, front +v), flat roof, 2 stories.
2. Openings/features: 8 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.6 m / total 8.4 m — two-story commercial form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 03000196 Sherman and Ross Block Building (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/2.5 = 2.90
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: double storefront with awnings/transoms and central entry reduced to side tokens; corbelled cornice/crown caps weak, eight upper windows present
footprintProblem: oversize — length beyond documented 50x85ft
