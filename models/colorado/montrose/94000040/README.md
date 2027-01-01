---
nrhp_ref: 94000040
name: Montrose County Courthouse
state: colorado
county: montrose
city: Montrose
address: 320 S. 1st St.
gers_id: 87365843-2ebe-4f49-94f9-c4c9e91635bc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.8760848875
lat: 38.478103974999996
eave_height_m: 12.2
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000040
sculpt: sculpt.py
anchor:
  lon: -107.8760848875
  lat: 38.478103974999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000E9B6D1313F85AC05DFA97A4323D4340E900D24815F85AC0590119952F3D434002F04FA912F85AC01A5245F12A3D434070D28FE10CF85AC06F939BF2323D4340C83F33880FF85AC090FBB1A4373D43409268B8B711F85AC0F13D6D9E343D434056DA3DD411F85AC0D324C2D0343D43400EC97F3713F85AC0219A2FE5323D43400E9B6D1313F85AC05DFA97A4323D4340
  bbox:
  - -107.8762991
  - 38.477873
  - -107.8757862
  - 38.4782606
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000040 — Montrose County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Classical Revival courthouse rectangular 65x130ft hipped red tile roof three stories raised basement rock-faced sandstone smooth accents terra cotta cornice, projecting central bay two-story Roman Doric portico entablature dentils semicircular diamond window stepped parapet.

## Match decision

score105 point-in+name margin75; 879m2 vs 65x130ft 785m2 close.
Chosen GERS `87365843-2ebe-4f49-94f9-c4c9e91635bc` v2, score 105.0, dist 0.0 m,
area 879 m², margin 75.1, sources OpenStreetMap, Microsoft ML Buildings, Overture height 9.979609489440918, name 'Montrose County Government Offices', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.60 'Montrose County Government Offices'"].
Anchor = footprint ring vertex-mean (-107.8760848875, 38.478103974999996), never the NRHP point [-107.87595914799999, 38.47804552000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 41.1×22.1 m block (u at 41.3°, front +v), hip roof, 3 stories.
2. Openings/features: 9 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 12.2 m / total 15.0 m — Overture 9.98m below 3-story eave; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 94000040 Montrose County Courthouse (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3.5/2/4/4.5 = 3.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: projecting central bay with two-story Roman Doric portico absent — identity feature missing; red tile hip and regular bays otherwise match
footprintProblem: none
